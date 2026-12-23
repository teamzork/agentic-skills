"""Run the documented candidate searches against a known cross-file duplicate."""
from collections import Counter
from pathlib import Path
import shlex
import subprocess

root = Path(__file__).resolve().parents[1]
fixture = root / "tests/ui-consistency"
skill = (root / "ui-consistency/SKILL.md").read_text()
files = sorted((fixture / "src").glob("*.tsx"))

for tool in ("rg", "grep"):
    # Exercise the actual example without evaluating Markdown as a shell script.
    command = next(line for line in skill.splitlines()
                   if line.startswith(tool + " ") and "| sort | uniq -d" in line)
    args = shlex.split(command.split(" | sort")[0])
    output = subprocess.check_output(args, cwd=fixture, text=True)
    candidates = [s for s, n in Counter(output.splitlines()).items() if n >= 2]
    shared = [s for s in candidates if sum(s in f.read_text() for f in files) >= 2]
    if len(candidates) != 2 or len(shared) != 1 or "bg-blue-600" not in shared[0]:
        raise SystemExit(f"{tool} failed to isolate the shared button: {candidates}")
    print(f"{tool}: found one cross-file button and excluded the same-file labels")
