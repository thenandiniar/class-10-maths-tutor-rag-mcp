from pydantic import BaseModel, Field


class VerificationRequest(BaseModel):
    steps: list[str] = Field(
        min_length=2,
        max_length=30,
        description="Mathematical equations in the order written by the student."
    )