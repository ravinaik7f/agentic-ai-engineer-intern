# Design Decisions and Limitations

I chose a personal productivity assistant because it provides a clear, bounded use case for demonstrating agentic tool selection. The agent can calculate, save notes, add tasks, list tasks, and retrieve the current date.

The LLM uses function/tool calling to select an action. Python executes only explicitly allowlisted functions. Arithmetic uses a restricted AST evaluator instead of `eval`. A maximum-step limit reduces the risk of an endless tool loop, and JSONL events provide a basic audit trail.

Limitations: the agent depends on an external LLM API; model output can be incorrect; local JSON files are not suitable for concurrent or multi-user production use; there is no authentication, encryption, approval workflow, or full monitoring dashboard. Live API behavior must be tested with a configured key.
