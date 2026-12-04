
def generate_hint(
    verification: dict,
    steps: list[str],
    learner_type: str = "quick"
):
    """
    Generate adaptive hints based on the learner's
    mathematical verification result.
    """

    learner_type = learner_type.lower().strip()

    if learner_type not in ["quick", "confused"]:
        learner_type = "quick"

    status = verification.get("status")

    # Case 1: All mathematical steps are correct.
    if status == "all_steps_correct":

        if learner_type == "quick":
            return {
                "learner_type": learner_type,
                "message": "Excellent work! Your mathematical steps are correct.",
                "hint": "Try solving another problem with different values."
            }

        return {
            "learner_type": learner_type,
            "message": "Great job! Your solution is mathematically correct.",
            "hint": (
                "You completed each step correctly. "
                "Practise a similar problem to strengthen your understanding."
            )
        }

    # Case 2: An incorrect mathematical step was found.
    if status == "incorrect_step_found":

        incorrect_step = verification.get("first_incorrect_step")
        incorrect_expression = verification.get("incorrect_expression")

        previous_step = steps[incorrect_step - 2]
        current_step = steps[incorrect_step - 1]

        if learner_type == "quick":
            return {
                "learner_type": learner_type,
                "message": (
                    f"Check your transition from step "
                    f"{incorrect_step - 1} to step {incorrect_step}."
                ),
                "hint": (
                    "Compare both equations carefully. "
                    "Which mathematical operation did you apply incorrectly?"
                ),
                "incorrect_step": incorrect_step,
                "incorrect_expression": incorrect_expression
            }

        return {
            "learner_type": learner_type,
            "message": f"Let's examine step {incorrect_step} together.",
            "hint": (
                f"Your previous equation was: {previous_step}. "
                f"You changed it to: {current_step}. "
                "Look at what changed between these two equations. "
                "Remember that an equation must remain balanced. "
                "Can you identify the operation that needs correcting?"
            ),
            "incorrect_step": incorrect_step,
            "incorrect_expression": incorrect_expression
        }

    # Case 3: Some steps could not be verified.
    if status == "needs_review":
        return {
            "learner_type": learner_type,
            "message": "Some mathematical steps need a closer look.",
            "hint": (
                "Please check that the equations are written clearly "
                "using supported mathematical notation."
            )
        }

    # Case 4: Insufficient information.
    return {
        "learner_type": learner_type,
        "message": "I need more information to guide you.",
        "hint": "Please provide at least two mathematical steps."
    }
