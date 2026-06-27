"""
test_runner.py
--------------
Executes the generated tests against the generated implementation
in an isolated subprocess and parses the results.
"""

import subprocess
import sys
import re


def run_tests(
    code_file: str,
    test_file: str,
    language: str,
    framework: str,
) -> dict:
    """
    Run the test file against the implementation file.

    Returns a dict:
        {
            "passed":       bool,   # True if all tests passed
            "total":        int,
            "passed_count": int,
            "failed":       int,
            "output":       str,    # raw stdout + stderr
        }
    """
    if language == "python":
        return _run_python(test_file, framework)
    else:
        return {
            "passed": False, "total": 0,
            "passed_count": 0, "failed": 0,
            "output": f"Language '{language}' not yet supported by the runner.",
        }


def _run_python(test_file: str, framework: str) -> dict:
    """Run Python tests with pytest or unittest."""
    if framework == "pytest":
        cmd = [sys.executable, "-m", "pytest", test_file, "-v", "--tb=short"]
    else:  # unittest
        # Convert path like output/test_solution.py → output.test_solution
        module = test_file.replace("/", ".").replace("\\", ".").removesuffix(".py")
        cmd = [sys.executable, "-m", "unittest", module, "-v"]

    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
    )

    combined = proc.stdout + proc.stderr

    if framework == "pytest":
        return _parse_pytest(combined, proc.returncode)
    else:
        return _parse_unittest(combined, proc.returncode)


def _parse_pytest(output: str, returncode: int) -> dict:
    """Parse pytest -v output."""
    passed = len(re.findall(r" PASSED", output))
    failed = len(re.findall(r" FAILED", output))
    errors = len(re.findall(r" ERROR", output))
    total  = passed + failed + errors

    # Also try the summary line: "5 passed, 1 failed"
    summary = re.search(r"(\d+) passed", output)
    if summary and total == 0:
        passed = int(summary.group(1))
        fm = re.search(r"(\d+) failed", output)
        failed = int(fm.group(1)) if fm else 0
        total  = passed + failed

    return {
        "passed":       returncode == 0,
        "total":        total,
        "passed_count": passed,
        "failed":       failed + errors,
        "output":       output,
    }


def _parse_unittest(output: str, returncode: int) -> dict:
    """Parse unittest -v output."""
    passed = len(re.findall(r"\.\.\.", output)) * 3 + len(re.findall(r" \.\n", output))
    failed = len(re.findall(r"FAIL:", output))
    errors = len(re.findall(r"ERROR:", output))

    # Try the summary line: "Ran N tests"
    ran = re.search(r"Ran (\d+) test", output)
    total = int(ran.group(1)) if ran else (passed + failed + errors)
    passed = total - failed - errors

    return {
        "passed":       returncode == 0,
        "total":        total,
        "passed_count": passed,
        "failed":       failed + errors,
        "output":       output,
    }