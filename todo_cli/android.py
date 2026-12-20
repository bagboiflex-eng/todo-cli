import shutil
import subprocess

def notify(title: str, content: str) -> bool:
    if not shutil.which("termux-notification"):
        return False
    subprocess.run(
        ["termux-notification", "--title", title, "--content", content, "--id", "todo-alert"],
        check=False
    )
    return True

def get_clipboard() -> str:
    if not shutil.which("termux-clipboard-get"):
        return ""
    res = subprocess.run(["termux-clipboard-get"], capture_output=True, text=True, check=False)
    return res.stdout.strip()
