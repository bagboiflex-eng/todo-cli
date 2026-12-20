from todo_cli.db import get_pending_tasks
from todo_cli.android import notify

def send_reminder():
    pending = get_pending_tasks()
    if not pending:
        return
    summary = f"You have {len(pending)} pending task(s). Top: {pending[0]['title']}"
    notify("Todo CLI Reminder", summary)

if __name__ == "__main__":
    send_reminder()
