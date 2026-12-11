"""
Сверяет ответы из task.md с реальным выводом solution.py на input.txt.

Запуск (из корня репозитория):
    python check_answers.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
YEAR = "2026"

ANSWER_RE = re.compile(
    r"\*\*(?:Ответ|Answer):\*\*\s*[`\"]?\s*(?P<val>[^\s`\"]+)",
    re.IGNORECASE,
)
PART_RE = re.compile(r"Part\s+(?P<n>[12]):\s*(?P<val>.+?)\s*$", re.MULTILINE)


def run_solution(day_dir: Path) -> dict[str, str]:
    """Запускает solution.py на input.txt и вытаскивает Part 1 / Part 2."""
    solution = day_dir / "solution.py"
    input_file = day_dir / "input.txt"
    if not solution.exists():
        return {"error": "нет solution.py"}
    if not input_file.exists():
        return {"error": "нет input.txt"}

    result = subprocess.run(
        [sys.executable, str(solution)],
        stdin=input_file.open("rb"),
        capture_output=True,
        timeout=600,
    )
    out = result.stdout.decode("utf-8", errors="replace")
    if result.returncode != 0:
        err = result.stderr.decode("utf-8", errors="replace").strip().splitlines()
        tail = err[-1] if err else "(без сообщения)"
        return {"error": f"exit {result.returncode}: {tail}"}

    parts = {m.group("n"): m.group("val").strip() for m in PART_RE.finditer(out)}
    return parts


def parse_task(task_file: Path) -> list[str]:
    """Возвращает значения из **Ответ:** / **Answer:** в порядке появления."""
    if not task_file.exists():
        return []
    text = task_file.read_text(encoding="utf-8")
    return [m.group("val").strip() for m in ANSWER_RE.finditer(text)]


def main() -> int:
    year_dir = ROOT / YEAR
    if not year_dir.exists():
        print(f"нет папки {year_dir}")
        return 1

    days = sorted(p for p in year_dir.iterdir() if p.is_dir() and p.name.startswith("day"))
    ok_all = True

    header = f"{'day':<7} {'part':<6} {'from task.md':<22} {'from solution.py':<22} {'status'}"
    print(header)
    print("-" * len(header))

    for day in days:
        task_answers = parse_task(day / "task.md")
        py = run_solution(day)

        if "error" in py:
            print(f"{day.name:<7} {'—':<6} {'—':<22} {'—':<22} ⚠  {py['error']}")
            ok_all = False
            continue

        for i, part in enumerate(("1", "2")):
            from_task = task_answers[i] if i < len(task_answers) else "(нет в task.md)"
            from_py = py.get(part, "(нет в выводе)")
            match = from_task == from_py
            status = "✅" if match else "❌"
            if not match:
                ok_all = False
            print(f"{day.name:<7} {part:<6} {from_task:<22} {from_py:<22} {status}")

    print()
    print("ВСЁ СОВПАЛО ✅" if ok_all else "ЕСТЬ РАСХОЖДЕНИЯ ❌")
    return 0 if ok_all else 2


if __name__ == "__main__":
    sys.exit(main())