import re
import sympy as sp

from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor
)

TRANSFORMATIONS = (
    standard_transformations
    + (implicit_multiplication_application, convert_xor)
)

ALLOWED_EXPRESSION = re.compile(r"^[0-9xX+\-*/().=\s^]+$")


def normalize_equation(equation: str):
    """Normalize common mathematical symbols and escaped Unicode."""

    replacements = {
        r"\\u00f7": "/",
        r"\u00f7": "/",
        r"\\u00F7": "/",
        r"\u00F7": "/",
        r"\\u00d7": "*",
        r"\u00d7": "*",
        r"\div": "/",
        r"\times": "*",
        r"\cdot": "*",
        "÷": "/",
        "×": "*",
        "−": "-",
        "–": "-",
    }

    for old, new in replacements.items():
        equation = equation.replace(old, new)

    return equation.strip()


def parse_equation(equation: str):
    if not isinstance(equation, str):
        raise ValueError("Equation must be text.")

    if len(equation) > 200:
        raise ValueError("Equation is too long.")

    equation = normalize_equation(equation)

    if equation.count("=") != 1:
        raise ValueError("Each step must contain exactly one equals sign.")

    if not ALLOWED_EXPRESSION.fullmatch(equation):
        raise ValueError("Equation contains unsupported characters.")

    left, right = equation.split("=")

    x = sp.Symbol("x")

    lhs = parse_expr(
        left.strip(),
        local_dict={"x": x, "X": x},
        transformations=TRANSFORMATIONS
    )

    rhs = parse_expr(
        right.strip(),
        local_dict={"x": x, "X": x},
        transformations=TRANSFORMATIONS
    )

    return sp.expand(lhs - rhs)


def equations_equivalent(eq1: str, eq2: str):
    try:
        expr1 = parse_equation(eq1)
        expr2 = parse_equation(eq2)

        if expr1 == 0 or expr2 == 0:
            return False

        ratio = sp.simplify(expr1 / expr2)

        return (
            ratio.is_number
            and ratio.is_finite is True
            and ratio != 0
        )

    except Exception:
        return None


def verify_steps(steps: list[str]):

    if len(steps) < 2:
        return {
            "status": "insufficient_steps",
            "message": "At least two mathematical steps are required.",
            "first_incorrect_step": None,
            "checks": []
        }

    checks = []

    for index in range(1, len(steps)):

        previous_step = steps[index - 1]
        current_step = steps[index]

        result = equations_equivalent(previous_step, current_step)

        if result is True:
            status = "correct"
        elif result is False:
            status = "incorrect"
        else:
            status = "unverified"

        checks.append({
            "from_step": index,
            "to_step": index + 1,
            "previous": previous_step,
            "current": current_step,
            "status": status
        })

        if result is False:
            return {
                "status": "incorrect_step_found",
                "first_incorrect_step": index + 1,
                "incorrect_expression": current_step,
                "checks": checks
            }

    if any(item["status"] == "unverified" for item in checks):
        overall_status = "needs_review"
    else:
        overall_status = "all_steps_correct"

    return {
        "status": overall_status,
        "first_incorrect_step": None,
        "checks": checks
    }