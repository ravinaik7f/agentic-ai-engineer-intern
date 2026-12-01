# Personal Productivity Agent

A small Python agent that uses an LLM tool-calling loop to help with personal productivity. Available tools calculate basic arithmetic, save notes, add/list tasks, and return the current system date.

## Setup

1. Install Python 3.10+.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and add your own API key.
5. Run: `python main.py`.

Never commit `.env` or expose an API key.

## Tests

Run `python -m pytest -q tests`. The tests cover local tool behavior; they do not test live LLM/API behavior.

## Safety and limitations

- Arithmetic is parsed using a restricted AST allowlist; Python `eval` is not used.
- The agent only executes tools in its explicit allowlist.
- A maximum tool-step count limits repeated calls.
- Events are written to a local JSONL log.
- This is a learning prototype, not production-ready software. It lacks authentication, encrypted storage, multi-user isolation, and a production monitoring stack.
- Live model behavior requires a valid API key and has not been verified by the included offline unit tests.
