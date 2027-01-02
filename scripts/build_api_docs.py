"""Extract local audit CLI options from the argument declarations."""

import argparse
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "docs/api/options.md"


def render():
    rows = ["# Audit command options", ""]
    scripts = sorted((ROOT / "scripts").glob("build_*_register.py"))
    for path in [ROOT / "tools/validate.py", *scripts, ROOT / "scripts/verify_oph_quotes.py"]:
        rows.extend([f"## `{path.relative_to(ROOT).as_posix()}`", ""])
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for call in ast.walk(tree):
            if not isinstance(call, ast.Call) or not isinstance(call.func, ast.Attribute):
                continue
            if call.func.attr != "add_argument":
                continue
            flags = ", ".join(ast.literal_eval(arg) for arg in call.args)
            options = {item.arg: ast.literal_eval(item.value) for item in call.keywords}
            required = " (required)" if options.get("required") else ""
            rows.append(f"- `{flags}`{required} — {options['help']}")
        rows.append("")
    return "\n".join(rows).encode()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    if parser.parse_args().write:
        TARGET.write_bytes(render())
    elif TARGET.read_bytes() != render():
        raise SystemExit("Regenerate the option index with --write")
