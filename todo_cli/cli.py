import argparse
import json
import sys
from rich.console import Console
from rich.table import Table
from todo_cli.android import get_clipboard
from todo_cli.db import add_task, complete_task, delete_task, get_all_tasks
from todo_cli.remind import send_reminder

console = Console()

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="SQLite + Termux CLI task manager.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_p = subparsers.add_parser("add", help="Add a new task")
    add_p.add_argument("title", nargs="?", help="Task description")
    add_p.add_argument("-p", "--priority", choices=["low", "normal", "high"], default="normal")
    add_p.add_argument("-c", "--clipboard", action="store_true", help="Use text from Android clipboard")

    done_p = subparsers.add_parser("done", help="Mark a task as completed")
    done_p.add_argument("task_id", type=int, help="ID of the task")

    del_p = subparsers.add_parser("delete", help="Remove a task")
    del_p.add_argument("task_id", type=int, help="ID of the task")

    list_p = subparsers.add_parser("list", help="List all tasks")
    list_p.add_argument("--json", action="store_true", dest="as_json", help="Output raw JSON")

    subparsers.add_parser("remind", help="Trigger an Android notification for pending tasks")

    return parser

def main(argv: list[str] | None = None):
    parser = build_parser()
    try:
        args = parser.parse_args(argv)

        if args.command == "add":
            text = get_clipboard() if args.clipboard else (args.title or "")
            task_id = add_task(text, priority=args.priority)
            console.print(f"[green]Added #{task_id} [{args.priority}]:[/green] {text.strip()}")

        elif args.command == "done":
            complete_task(args.task_id)
            console.print(f"[green]Completed #{args.task_id}[/green]")

        elif args.command == "delete":
            delete_task(args.task_id)
            console.print(f"[yellow]Deleted #{args.task_id}[/yellow]")

        elif args.command == "remind":
            send_reminder()
            console.print("[cyan]Reminder check triggered.[/cyan]")

        elif args.command == "list":
            tasks = get_all_tasks()
            if args.as_json:
                print(json.dumps(tasks, indent=2))
                return
            if not tasks:
                console.print("[yellow]No tasks yet. Run 'todo add' to create one.[/yellow]")
                return

            table = Table(title="Your Tasks (SQLite)")
            table.add_column("ID", style="cyan", no_wrap=True)
            table.add_column("Priority", style="magenta")
            table.add_column("Task", style="white")
            table.add_column("Status", style="green")

            for t in tasks:
                status = "Done" if t["done"] else "Pending"
                table.add_row(str(t["id"]), t["priority"], t["title"], status)
            console.print(table)

    except (ValueError, KeyError) as e:
        console.print(f"[red]Error:[/red] {e}", style="bold")
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(130)

if __name__ == "__main__":
    main()
