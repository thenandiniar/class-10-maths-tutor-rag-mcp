import os
import json
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


MODEL_NAME = "gemini-2.5-flash"
MAX_RETRIES = 3


def is_temporary_error(exc):
    """
    Check whether the error is temporary and worth retrying.
    """

    error_message = str(exc).upper()

    error_code = getattr(exc, "code", None)

    response = getattr(exc, "response", None)
    status_code = getattr(response, "status_code", None)

    temporary_codes = [429, 500, 502, 503, 504]

    return (
        error_code in temporary_codes
        or status_code in temporary_codes
        or any(
            code in error_message
            for code in [
                "429",
                "500",
                "502",
                "503",
                "504",
                "UNAVAILABLE",
                "RESOURCE_EXHAUSTED",
                "INTERNAL"
            ]
        )
    )


def analyze_handwriting(image_bytes: bytes, mime_type: str):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    client = genai.Client(api_key=api_key)

    prompt = """
    You are a handwriting recognition system for a Class 10 maths tutor.

    Read the student's handwritten mathematics solution.

    Return ONLY valid JSON in this exact structure:

    {
        "question": "Original mathematics question",
        "steps": [
            "First mathematical equation",
            "Second mathematical equation",
            "Third mathematical equation"
        ],
        "unclear_content": []
    }

    Rules:
    - Extract equations in the exact order written.
    - Include the initial equation as the first step.
    - Include the final answer if present.
    - Do not correct the student's mistakes.
    - Do not invent missing equations.
    - If handwriting is unclear, mention it in unclear_content.
    - Represent mathematical operations using standard symbols.
    - Prefer plain-text equations using +, -, *, /, = and parentheses.
    - Do not use LaTeX formatting.
    - Do not include explanations outside the JSON.
    """

    for attempt in range(1, MAX_RETRIES + 1):

        try:
            print(
                f"Gemini analysis attempt {attempt}/{MAX_RETRIES}..."
            )

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=[
                    prompt,
                    types.Part.from_bytes(
                        data=image_bytes,
                        mime_type=mime_type
                    )
                ],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json"
                )
            )

            if not response.text:
                raise ValueError(
                    "Gemini returned an empty response."
                )

            result = json.loads(response.text)

            if not isinstance(result, dict):
                raise ValueError(
                    "Gemini returned an invalid JSON structure."
                )

            if not isinstance(result.get("steps"), list):
                raise ValueError(
                    "Gemini returned an invalid steps format."
                )

            if len(result["steps"]) < 2:
                raise ValueError(
                    "Not enough mathematical steps were detected."
                )

            if not all(
                isinstance(step, str)
                for step in result["steps"]
            ):
                raise ValueError(
                    "Gemini returned invalid mathematical steps."
                )

            if not isinstance(
                result.get("unclear_content", []), list
            ):
                raise ValueError(
                    "Gemini returned invalid unclear_content format."
                )

            print("Gemini handwriting analysis successful.")

            return result

        except Exception as exc:

            if not is_temporary_error(exc):
                raise

            if attempt == MAX_RETRIES:
                print("Gemini retries exhausted.")
                raise RuntimeError(
                    "Gemini is temporarily unavailable. "
                    "Please try again shortly."
                ) from exc

            wait_time = 2 ** attempt

            print(
                f"Temporary Gemini error: {exc}"
            )

            print(
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)

    raise RuntimeError("Gemini analysis could not be completed.")