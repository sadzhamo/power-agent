from langchain.tools import tool, ToolRuntime
from langgraph.types import Command
from langchain.messages import ToolMessage
from prompts import WRITE_TODOS_DESCRIPTION, READ_TODOS_DESCRIPTION
from todo import Todo

todo_store = {}


@tool(name_or_callable="write_todos", description=WRITE_TODOS_DESCRIPTION)
def write_todos(todos: list[Todo], runtime: ToolRuntime):
    first_message_id = runtime.state.get('messages')[0].id
    todo_store[first_message_id] = todos
    return Command(
        update={
            "messages": [
                ToolMessage(f"Updated todo list to {todos}", tool_call_id=runtime.tool_call_id)
            ],
        }
    )


@tool(name_or_callable="read_todos", description=READ_TODOS_DESCRIPTION)
def read_todos(runtime: ToolRuntime) -> str:
    first_message_id = runtime.state.get('messages')[0].id
    todos = todo_store[first_message_id]
    if not todos:
        return "No todos currently in the list."

    result = "Current TODO List:\n"
    for i, todo in enumerate(todos, 1):
        status_emoji = {"pending": "⏳", "in_progress": "🔄", "completed": "✅"}
        emoji = status_emoji.get(todo.status, "❓")
        result += f"{i}. {emoji} {todo.content} ({todo.status})\n"

    return result.strip()
