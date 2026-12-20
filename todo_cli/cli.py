import argparse
import json
import sys
from rich.console import Console
from rich.table import Table
from todo_cli.storage import add_task, complete_task, delete_task, load_tasks

console = Console()

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="A modern CLI task manager.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_p = subparsers.add_parser("add", help="Add a new task to your list")
    add_p.add_argument("title", help="Task description")

    done_p = subparsers.add_parser("done", help="Mark a task as completed")
    done_p.add_argument("task_id", type=int, help="ID of the task")

    del_p = subparsers.add_parser("delete", help="Remove a task from your list")
    del_p.add_argument("task_id", type=int, help="ID of the task")

    list_p = subparsers.add_parser("list", help="List all saved tasks")
    list_p.add_argument("--json", action="store_true", dest="as_json", help="Output raw JSON")

    return parser

def main(argv: list[str] | None = None):
    parser = build_parser()
    try:
        args = parser.parse_args(argv)

        if args.command == "add":
            task = add_task(args.title)
            console.print(f"[green]Added #{task['id']}:[/green] {task['title']}")

        elif args.command == "done":
            task = complete_task(args.task_id)
            console.print(f"[green]Completed #{task['id']}:[/green] {task['title']}")

        elif args.command == "delete":
            task = delete_task(args.task_id)
            console.print(f"[yellow]Deleted #{task['id']}:[/yellow] {task['title']}")

        elif args.command == "list":
            tasks = load_tasks()
            if args.as_json:
                print(json.dumps(tasks, indent=2))
                return
            if not tasks:
                console.print("[yellow]No tasks yet. Run 'todo add' to create one.[/yellow]")
                return

            table = Table(title="Your Tasks")
            table.add_column("ID", style="cyan", no_wrap=True)
            table.add_column("Task", style="white")
            table.add_column("Status", style="green")

            for t in tasks:
                status = "Done" if t["done"] else "Pending"
                table.add_row(str(t["id"]), t["title"], status)
            console.print(table)

    except (ValueError, KeyError) as e:
        console.print(f"[red]Error:[/red] {e}", style="bold")
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(130)

if __name__ == "__main__":
    main()
