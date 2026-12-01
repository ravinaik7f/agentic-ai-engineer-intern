# Suggested Form Answers — Review and Personalize Before Submission

## Role
Agentic AI Engineer Intern

## Domain / goal
Personal productivity and task management. The goal is to build an AI agent that understands user instructions, selects suitable tools, performs bounded tasks, and summarizes the result.

## Assumptions / mock data
I assumed one user runs the agent locally. Notes and tasks are stored in local JSON files. I manually created synthetic test cases. The sample transcript is illustrative, not a live LLM execution.

## Design decisions / limitations
See `artifacts/design_decisions.md`. In short, the agent uses LLM tool calling with a local allowlist, restricted arithmetic parsing, a maximum-step limit, and JSONL event logging. It is a learning prototype and is not production-ready.

## Approach / precision / recall / production readiness
The model receives the request and tool descriptions, then may select a tool. Python validates the tool name and executes the local function. Offline unit tests cover selected local tool behavior. Precision and recall have not been measured because live model predictions have not been collected and scored. Production work would include authentication, encrypted storage, monitoring dashboards, robust retries/timeouts, and approval controls.

## Test trace generation / labels
I manually created synthetic test inputs for tool use, direct answers, and unsupported requests. Each trace includes an expected behavior label. These are not real user conversations or observed model outputs.

Enter your actual time spent in the form. Do not claim live testing, measured precision/recall, or independent authorship unless those statements are true for you.
