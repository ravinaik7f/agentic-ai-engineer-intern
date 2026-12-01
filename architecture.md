# Architecture

1. User submits a natural-language request in the CLI.
2. `agent.py` sends the request and available tool schemas to the LLM.
3. The LLM may return a final response or request an allowlisted tool.
4. `agent.py` validates the tool name, parses JSON arguments, runs the local function, and returns the result to the LLM.
5. The loop stops on a final response or after the configured step limit.
6. Important tool and response events are written to a JSONL log.

The model proposes tool calls; local Python code enforces the tool allowlist. This prototype does not include authentication or remote deployment.
