import json
import os
import tempfile
from pathlib import Path

DEFAULT_DB = Path.home() / ".todo-cli" / "tasks.json"

def load_tasks(db_path: Path = DEFAULT_DB) -> list[dict]:
    if not db_path.exists():
        return []
    return json.loads(db_path.read_text(encoding="utf-8"))

def save_tasks(tasks: list[dict], db_path: Path = DEFAULT_DB) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=db_path.parent, text=True)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2)
        os.replace(tmp_name, db_path)
    except Exception:
        os.unlink(tmp_name)
        raise

def add_task(title: str, db_path: Path = DEFAULT_DB) -> dict:
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("Task title cannot be empty.")
    tasks = load_tasks(db_path)
    next_id = max((t["id"] for t in tasks), default=0) + 1
    new_task = {"id": next_id, "title": cleaned, "done": False}
    tasks.append(new_task)
    save_tasks(tasks, db_path)
    return new_task

def complete_task(task_id: int, db_path: Path = DEFAULT_DB) -> dict:
    tasks = load_tasks(db_path)
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks, db_path)
            return task
    raise KeyError(f"Task #{task_id} not found.")

def delete_task(task_id: int, db_path: Path = DEFAULT_DB) -> dict:
    tasks = load_tasks(db_path)
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            removed = tasks.pop(i)
            save_tasks(tasks, db_path)
            return removed
    raise KeyError(f"Task #{task_id} not found.")
