# todo-cli

A fast command-line task manager built with Python, SQLite, Rich, and Termux:API.

## Install directly from GitHub

Using `pip`:
```bash
pip install git+https://github.com
```

Or install in an isolated environment using `pipx` / `uv`:
```bash
pipx install git+https://github.com
# or run without permanently installing:
uvx --from git+https://github.com todo --help
```

## Usage
```bash
todo add "Ship CLI project" -p high
todo add -c
todo list
todo done 1
todo delete 1
```
