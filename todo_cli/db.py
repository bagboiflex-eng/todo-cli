import sqlite3
from pathlib import Path

DB_PATH = Path.home() / ".todo-cli" / "tasks.db"

def get_conn(db_path: Path = DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            priority TEXT DEFAULT 'normal',
            done INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    return conn

def add_task(title: str, priority: str = "normal", db_path: Path = DB_PATH) -> int:
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("Task title cannot be empty.")
    with get_conn(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO tasks (title, priority) VALUES (?, ?)",
            (cleaned, priority)
        )
        return cur.lastrowid

def get_all_tasks(db_path: Path = DB_PATH) -> list[dict]:
    with get_conn(db_path) as conn:
        rows = conn.execute("SELECT * FROM tasks ORDER BY done ASC, id ASC").fetchall()
        return [dict(r) for r in rows]

def get_pending_tasks(db_path: Path = DB_PATH) -> list[dict]:
    with get_conn(db_path) as conn:
        rows = conn.execute("SELECT * FROM tasks WHERE done = 0 ORDER BY id ASC").fetchall()
        return [dict(r) for r in rows]

def complete_task(task_id: int, db_path: Path = DB_PATH) -> None:
    with get_conn(db_path) as conn:
        cur = conn.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))
        if cur.rowcount == 0:
            raise KeyError(f"Task #{task_id} not found.")

def delete_task(task_id: int, db_path: Path = DB_PATH) -> None:
    with get_conn(db_path) as conn:
        cur = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        if cur.rowcount == 0:
            raise KeyError(f"Task #{task_id} not found.")
