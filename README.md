# todo-cli

A fast command-line task manager built with Python, SQLite, Rich, and Termux:API.

## Features
- **SQLite storage:** Safe, local persistence in `~/.todo-cli/tasks.db`
- **Priority levels:** Tag tasks as `low`, `normal`, or `high`
- **Android integration:** Add tasks from clipboard (`-c`) and trigger scheduled background notifications via `termux-job-scheduler`
- **Script-friendly:** Supports `--json` output for automation

## Installation
```bash
pip install -e ".[dev]"
```

## Usage
```bash
todo add "Ship CLI project" -p high
todo add -c
todo list
todo done 1
todo delete 1
```
