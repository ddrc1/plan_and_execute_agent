from pydantic import BaseModel, Field


class TodoListOutput(BaseModel):
    steps: list[str] = Field(description="A todo list containing the tasks. For each step, use clear and actionable content descriptions")