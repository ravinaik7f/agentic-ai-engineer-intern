import json
import pytest
from agent import tools

def test_calculate_basic_arithmetic():
    assert tools.calculate("(12 + 8) * 2") == {"result": 40}

def test_calculate_rejects_unsafe_expression():
    with pytest.raises(ValueError):
        tools.calculate("__import__('os').system('echo unsafe')")

def test_save_note_persists(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "DATA_DIR", tmp_path)
    monkeypatch.setattr(tools, "NOTES_FILE", tmp_path / "notes.json")
    result = tools.save_note("Call the recruiter")
    assert result["saved"] is True
    assert json.loads((tmp_path / "notes.json").read_text())[0]["note"] == "Call the recruiter"

def test_add_and_list_tasks(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "DATA_DIR", tmp_path)
    monkeypatch.setattr(tools, "TASKS_FILE", tmp_path / "tasks.json")
    tools.add_task("Prepare interview")
    assert tools.list_tasks()["tasks"][0]["task"] == "Prepare interview"

def test_empty_task_rejected():
    with pytest.raises(ValueError):
        tools.add_task(" ")
