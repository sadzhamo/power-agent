from typing import Literal, NotRequired
from langchain.agents import AgentState
from pydantic import BaseModel, Field


class Todo(BaseModel):
    """A structured task item for tracking progress through complex workflows."""

    content: str = Field(description="Short, specific description of the task")
    status: Literal["pending", "in_progress", "completed"] = Field(
        description="Current state - pending, in_progress, or completed")
