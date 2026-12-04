import re
import subprocess
from pathlib import Path

task_dir = Path(__file__).resolve().parents[2] / "Tasks" / "task2"
command = [
    "openssl", "enc", "-d", "-aes-256-cbc", "-md", "sha256",
    "-in", f"{task_dir}/secret_10.txt.enc", "-pass", "stdin",
]

with (task_dir / "words.txt").open(encoding="utf-8") as words:
    for line in words:
        password = line.rstrip("\n")
        result = subprocess.run(
            command, input=(password + "\n").encode(), capture_output=True
        )
        flag = result.stdout.rstrip(b"\r\n")
        if result.returncode == 0:
            print(f"Пароль: {password}")
            print(f"Флаг: {flag.decode()}")
            break
