import shutil
import subprocess
import tempfile
from pathlib import Path


source = Path(__file__).with_name("main.py")

with tempfile.TemporaryDirectory() as temp_dir:
    temp_path = Path(temp_dir)
    shutil.copy2(source, temp_path / "main.py")
    subprocess.run(["python", "main.py"], cwd=temp_path, check=True)
    entry = (temp_path / "entry.txt").read_text()

    assert 1 <= len(entry) <= 120, f"entry.txt must contain 1..120 characters; got {len(entry)}"
    assert entry.strip(), "entry.txt must not contain only whitespace"

print("OK")
