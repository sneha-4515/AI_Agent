"""
AI Code Agent
=============
Generates implementation code + unit tests for a given requirement,
then validates the code by actually running the tests.

Usage:
    python agent.py
    python agent.py --requirement "Write a stack implementation in Python"
    python agent.py --requirement "..." --language python --framework pytest
"""

import argparse
import sys
from code_generator import generate_code, generate_tests
from test_runner import run_tests
from utils import print_phase, print_success, print_error, print_code_block, save_files


def run_agent(requirement: str, language: str = "python", framework: str = "pytest") -> dict:
    """
    Full agent pipeline:
      1. Generate implementation code
      2. Generate unit tests
      3. Run the tests against the implementation
      4. If tests fail, attempt one auto-fix
      5. Return a result summary
    """

    print(f"\n{'='*60}")
    print(f"  AI CODE AGENT")
    print(f"{'='*60}")
    print(f"  Requirement : {requirement}")
    print(f"  Language    : {language}")
    print(f"  Framework   : {framework}")
    print(f"{'='*60}\n")

    # ── Phase 1: Generate implementation ──────────────────────────
    print_phase(1, "Generating implementation code")
    code = generate_code(requirement, language)
    print_code_block("Generated Code", code)

    # ── Phase 2: Generate tests ────────────────────────────────────
    print_phase(2, "Generating unit tests")
    tests = generate_tests(requirement, code, language, framework)
    print_code_block("Generated Tests", tests)

    # ── Phase 3: Save files ────────────────────────────────────────
    print_phase(3, "Saving files to disk")
    paths = save_files(code, tests, language, framework)
    print(f"  ✔ Implementation : {paths['code_file']}")
    print(f"  ✔ Tests          : {paths['test_file']}\n")

    # ── Phase 4: Run tests ─────────────────────────────────────────
    print_phase(4, "Running tests")
    result = run_tests(paths["code_file"], paths["test_file"], language, framework)

    if result["passed"]:
        print_success(f"All {result['total']} tests passed!")
    else:
        print_error(f"{result['failed']} of {result['total']} tests failed.")
        print(f"\n{result['output']}")

        # ── Phase 5: Auto-fix (one attempt) ───────────────────────
        print_phase(5, "Auto-fixing based on test failures")
        fixed_code = generate_code(
            requirement, language,
            extra_context=(
                f"Previous implementation had test failures.\n"
                f"Fix the implementation so all tests pass.\n\n"
                f"Failing test output:\n{result['output']}\n\n"
                f"Tests that must pass:\n{tests}"
            )
        )
        print_code_block("Fixed Code", fixed_code)

        paths = save_files(fixed_code, tests, language, framework)
        result = run_tests(paths["code_file"], paths["test_file"], language, framework)

        if result["passed"]:
            print_success(f"Fixed! All {result['total']} tests now pass.")
            code = fixed_code
        else:
            print_error("Auto-fix did not resolve all failures. Review manually.")

    print(f"\n{'='*60}")
    print("  SUMMARY")
    print(f"{'='*60}")
    print(f"  Total tests  : {result['total']}")
    print(f"  Passed       : {result['passed_count']}")
    print(f"  Failed       : {result['failed']}")
    print(f"  Status       : {'✅ PASS' if result['passed'] else '❌ FAIL'}")
    print(f"  Code file    : {paths['code_file']}")
    print(f"  Test file    : {paths['test_file']}")
    print(f"{'='*60}\n")

    return {
        "code": code,
        "tests": tests,
        "result": result,
        "paths": paths,
    }


def main():
    parser = argparse.ArgumentParser(description="AI Code Agent")
    parser.add_argument("--requirement", "-r", type=str, help="What to build")
    parser.add_argument("--language", "-l", type=str, default="python",
                        choices=["python"], help="Programming language (python supported)")
    parser.add_argument("--framework", "-f", type=str, default="pytest",
                        choices=["pytest", "unittest"], help="Test framework")
    args = parser.parse_args()

    requirement = args.requirement
    if not requirement:
        print("\nEnter your requirement (press Enter twice when done):")
        lines = []
        while True:
            line = input()
            if line == "" and lines:
                break
            lines.append(line)
        requirement = "\n".join(lines)

    if not requirement.strip():
        print_error("No requirement provided. Exiting.")
        sys.exit(1)

    run_agent(requirement, args.language, args.framework)


if __name__ == "__main__":
    main()