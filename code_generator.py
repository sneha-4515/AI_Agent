"""
code_generator.py
-----------------
Calls the OpenAI API to generate implementation code and unit tests.
"""

import re
from openai import OpenAI

client = OpenAI()   # reads OPENAI_API_KEY from environment
MODEL  = "gpt-4o"


def _call(system: str, user: str) -> str:
    """Send a prompt to OpenAI and return the text response."""
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=4096,
        messages=[
            {"role": "system", "content": system},
            {"role": "user",   "content": user},
        ],
    )
    return response.choices[0].message.content

#regex
def _extract_code(text: str) -> str:
    """Pull the first fenced code block out of a response."""
    match = re.search(r"```(?:\w+)?\n([\s\S]*?)```", text)
    if match:
        return match.group(1).strip()
    return text.strip()


def generate_code(requirement: str, language: str, extra_context: str = "") -> str:
    """
    Generate implementation code for the given requirement.

    Args:
        requirement:   Natural-language description of what to build.
        language:      Target programming language.
        extra_context: Optional extra instructions (used during auto-fix).

    Returns:
     6   Clean source code string (no markdown fences).
    """
    system = (
        f"You are an expert {language} developer. "
        "Respond with ONLY a single fenced code block containing the implementation. "
        "No prose, no explanation — just the code block."
    )

    user = f"Requirement:\n{requirement}"
    if extra_context:
        user += f"\n\nAdditional context:\n{extra_context}"

    raw = _call(system, user)
    return _extract_code(raw)


def generate_tests(
    requirement: str,
    implementation: str,
    language: str,
    framework: str,
) -> str:
    """
    Generate unit tests for the given implementation.

    Args:
        requirement:     Original natural-language requirement.
        implementation:  The generated implementation code.
        language:        Target programming language.
        framework:       Test framework (pytest, unittest, …).

    Returns:
        Clean test source code string (no markdown fences).
    """
    system = (
        f"You are a senior {language} QA engineer. "
        f"Respond with ONLY a single fenced code block containing {framework} tests. "
        "No explanation, no prose — just the test code block."
    )

    user = (
        f"Requirement:\n{requirement}\n\n"
        f"Implementation:\n```\n{implementation}\n```\n\n"
        f"Write comprehensive {framework} unit tests covering:\n"
        "  - Happy path / normal inputs\n"
        "  - Edge cases\n"
        "  - Boundary conditions\n"
        "  - Invalid / unexpected inputs\n\n"
        "Important rules:\n"
        "  - Import the implementation from 'solution' (e.g. `from solution import my_func`)\n"
        "  - Every test must be a standalone function or method\n"
        "  - Use clear, descriptive test names\n"
        f"  - Use only {framework} — no other test libraries"
    )

    raw = _call(system, user)
    return _extract_code(raw)
