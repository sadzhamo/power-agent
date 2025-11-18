from langchain.agents import create_agent
from llms import llm
from prompts import HEALTH_ENV_IMPACT_ASSESSOR_PROMPT
from langchain.tools import tool

health_env_impact_assessor_subagent = create_agent(
    model=llm,
    system_prompt=HEALTH_ENV_IMPACT_ASSESSOR_PROMPT,
    tools=[]
)


@tool(
    name_or_callable="health_env_impact_assessor_subagent",
    description="health and env impact assessor subagent for the Arizona power‑sector program"
)
def call_health_env_impact_assessor_subagent(query: str) -> str:
    result = health_env_impact_assessor_subagent.invoke({
        "messages": [{"role": "user", "content": query}]
    })

    return result["messages"][-1].content  # -1 because we want the subagent's message
