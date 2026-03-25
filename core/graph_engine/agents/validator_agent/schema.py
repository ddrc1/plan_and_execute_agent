from pydantic import BaseModel, Field


class ValidatorOutput(BaseModel):
    validation_approved: bool = Field(description="")
    additional_todo_steps: list[str] = Field(description="")