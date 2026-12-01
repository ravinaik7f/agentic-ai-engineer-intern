"""LLM tool-calling loop with step limit and JSONL event logging."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from .tools import TOOL_FUNCTIONS, TOOL_SCHEMAS

load_dotenv()
LOG_FILE = Path("agent_events.jsonl")

def _log(event):
    record = {"timestamp": datetime.now(timezone.utc).isoformat(), **event}
    with LOG_FILE.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(record) + "\n")

def run_agent(user_request, max_steps=5):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Configuration needed: set OPENAI_API_KEY in your environment or .env file."
    client = OpenAI(api_key=api_key)
    messages = [
        {"role": "system", "content": "You are a careful personal productivity assistant. Use tools when needed. Do not claim an action succeeded unless its tool succeeded. Ask for clarification when required."},
        {"role": "user", "content": user_request},
    ]
    for step in range(max_steps):
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            messages=messages,
            tools=TOOL_SCHEMAS,
            tool_choice="auto",
        )
        message = response.choices[0].message
        if not message.tool_calls:
            answer = message.content or "I couldn't produce a response."
            _log({"event": "final_response", "step": step + 1})
            return answer
        messages.append(message)
        for call in message.tool_calls:
            name = call.function.name
            try:
                args = json.loads(call.function.arguments or "{}")
                if name not in TOOL_FUNCTIONS:
                    raise ValueError("Tool is not allowed.")
                result = TOOL_FUNCTIONS[name](**args)
                _log({"event": "tool_success", "tool": name})
            except Exception as exc:
                result = {"error": str(exc)}
                _log({"event": "tool_error", "tool": name, "error": str(exc)})
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
    _log({"event": "max_steps_reached", "max_steps": max_steps})
    return "I reached the tool-use limit. Please simplify the request or try again."
