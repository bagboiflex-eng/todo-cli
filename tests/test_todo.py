import pytest
from todo_cli.cli import main
from todo_cli.db import add_task, complete_task, delete_task, get_all_tasks

def test_sqlite_lifecycle(tmp_path):
    db = tmp_path / "test_tasks.db"
    t_id = add_task("Ship SQLite CLI", priority="high", db_path=db)
    
    tasks = get_all_tasks(db_path=db)
    assert len(tasks) == 1
    assert tasks[0]["priority"] == "high"
    assert tasks[0]["done"] == 0

    complete_task(t_id, db_path=db)
    assert get_all_tasks(db_path=db)[0]["done"] == 1

    delete_task(t_id, db_path=db)
    assert get_all_tasks(db_path=db) == []

def test_cli_help(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    assert "SQLite + Termux CLI" in capsys.readouterr().out
