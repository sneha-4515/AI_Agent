"""
utils.py
--------
Helper functions for printing and saving generated files.
"""

import os

OUTPUT_DIR = "output"


def _ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def save_files(code: str, tests: str, language: str, framework: str) -> dict:
    """
    Save implementation and test files to the output/ directory.

    Returns:
        {"code_file": str, "test_file": str}
    """
    _ensure_output_dir()

    ext_map = {"python": "py"}
    ext = ext_map.get(language, "py")

    code_file = os.path.join(OUTPUT_DIR, f"solution.{ext}")
    test_file  = os.path.join(OUTPUT_DIR, f"test_solution.{ext}")

    with open(code_file, "w", encoding="utf-8") as f:
        f.write(code)

    with open(test_file, "w", encoding="utf-8") as f:
        f.write(tests)

    return {"code_file": code_file, "test_file": test_file}


def print_phase(number: int, title: str):
    print(f"\n── Phase {number}: {title} {'─' * max(0, 45 - len(title))}")


def print_success(message: str):
    print(f"\n  ✅ {message}")


def print_error(message: str):
    print(f"\n  ❌ {message}")


def print_code_block(title: str, code: str, max_lines: int = 40):
    """Print a syntax-highlighted-ish code block to the terminal."""
    lines = code.splitlines()
    shown = lines[:max_lines]
    truncated = len(lines) > max_lines

    bar = "─" * 56
    print(f"\n  ┌─ {title} {bar[:max(0,52-len(title))]}")
    for line in shown:
        print(f"  │  {line}")
    if truncated:
        print(f"  │  ... ({len(lines) - max_lines} more lines)")
    print(f"  └{'─'*58}\n")