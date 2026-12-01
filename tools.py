"""Local tools for the productivity agent. No eval or shell execution is used."""
import ast
import json
import operator
from datetime import date
from pathlib import Path

DATA_DIR = Path("agent_data")
NOTES_FILE = DATA_DIR / "notes.json"
TASKS_FILE = DATA_DIR / "tasks.json"

_ALLOWED_BINOPS = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod, ast.Pow: operator.pow,
}
_ALLOWED_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}

def _read_items(path):
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))

def _write_items(path, items):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(items, indent=2), encoding="utf-8")

def _safe_number(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BINOPS:
        left, right = _safe_number(node.left), _safe_number(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 8:
            raise ValueError("Exponent is too large.")
        return _ALLOWED_BINOPS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARY:
        return _ALLOWED_UNARY[type(node.op)](_safe_number(node.operand))
    raise ValueError("Only basic arithmetic is supported.")

def calculate(expression):
    if len(expression) > 100:
        raise ValueError("Expression is too long.")
    return {"result": _safe_number(ast.parse(expression, mode="eval").body)}

def save_note(note):
    if not note.strip():
        raise ValueError("Note cannot be empty.")
    items = _read_items(NOTES_FILE)
    items.append({"note": note.strip(), "date": date.today().isoformat()})
    _write_items(NOTES_FILE, items)
    return {"saved": True, "count": len(items)}

def add_task(task):
    if not task.strip():
        raise ValueError("Task cannot be empty.")
    items = _read_items(TASKS_FILE)
    items.append({"task": task.strip(), "done": False})
    _write_items(TASKS_FILE, items)
    return {"added": True, "count": len(items)}

def list_tasks():
    return {"tasks": _read_items(TASKS_FILE)}

def get_current_date():
    return {"date": date.today().isoformat()}

TOOL_FUNCTIONS = {
    "calculate": calculate,
    "save_note": save_note,
    "add_task": add_task,
    "list_tasks": list_tasks,
    "get_current_date": get_current_date,
}

TOOL_SCHEMAS = [
    {"type": "function", "function": {"name": "calculate", "description": "Calculate a basic arithmetic expression.", "parameters": {"type": "object", "properties": {"expression": {"type": "string"}}, "required": ["expression"], "additionalProperties": False}}},
    {"type": "function", "function": {"name": "save_note", "description": "Save a short note locally.", "parameters": {"type": "object", "properties": {"note": {"type": "string"}}, "required": ["note"], "additionalProperties": False}}},
    {"type": "function", "function": {"name": "add_task", "description": "Add a task to the local task list.", "parameters": {"type": "object", "properties": {"task": {"type": "string"}}, "required": ["task"], "additionalProperties": False}}},
    {"type": "function", "function": {"name": "list_tasks", "description": "List saved tasks.", "parameters": {"type": "object", "properties": {}, "additionalProperties": False}}},
    {"type": "function", "function": {"name": "get_current_date", "description": "Get today's local system date.", "parameters": {"type": "object", "properties": {}, "additionalProperties": False}}},
]
