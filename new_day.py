"""Legt einen neuen Tag aus dem Template an.

Beispiel:
    python new_day.py 2023 5 seeds
    -> src/2023/05/seeds_01.py, seeds_01_test.py, seeds_02.py, seeds_02_test.py
"""

import argparse
from pathlib import Path
from string import Template

ROOT = Path(__file__).parent
TEMPLATE_DIR = ROOT / "template"


def main():
    parser = argparse.ArgumentParser(description="Neuen Advent-of-Code-Tag aus dem Template anlegen")
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)
    parser.add_argument("name", help="Dateiname-Präfix, z.B. 'seeds'")
    parser.add_argument("--parts", type=int, nargs="+", default=[1, 2], help="welche Teile anlegen (Standard: 1 2)")
    args = parser.parse_args()

    target_dir = ROOT / "src" / str(args.year) / f"{args.day:02d}"
    target_dir.mkdir(parents=True, exist_ok=True)

    solution_tmpl = (TEMPLATE_DIR / "solution.py.tmpl").read_text(encoding="UTF-8")
    test_tmpl = Template((TEMPLATE_DIR / "solution_test.py.tmpl").read_text(encoding="UTF-8"))

    for part in args.parts:
        module = f"{args.name}_{part:02d}"
        files = {
            target_dir / f"{module}.py": solution_tmpl,
            target_dir / f"{module}_test.py": test_tmpl.substitute(module=module),
        }
        for path, content in files.items():
            if path.exists():
                print(f"übersprungen (existiert schon): {path.relative_to(ROOT)}")
                continue
            path.write_text(content, encoding="UTF-8")
            print(f"angelegt: {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
