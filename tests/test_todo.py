import pytest
from todo_cli.cli import main
from todo_cli.storage import add_task, complete_task, delete_task, load_tasks

def test_storage_lifecycle(tmp_path):
    db = tmp_path / "tasks.json"
    t1 = add_task("Write unit tests", db_path=db)
    assert t1["id"] == 1
    
    complete_task(1, db_path=db)
    assert load_tasks(db_path=db)[0]["done"] is True
    
    delete_task(1, db_path=db)
    assert load_tasks(db_path=db) == []

def test_cli_help(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    assert "A modern CLI task manager" in capsys.readouterr().out
