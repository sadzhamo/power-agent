from langchain.agents import create_agent
from llms import llm
from prompts import INNOVATION_TECH_RADAR_SCOUT_PROMPT
from langchain.tools import tool

innovation_tech_radar_scout_subagent = create_agent(
    model=llm,
    system_prompt=INNOVATION_TECH_RADAR_SCOUT_PROMPT,
    tools=[]
)


@tool(
    name_or_callable="innovation_tech_radar_scout_subagent",
    description="innovation and tech-radar scout for the Arizona power‑sector program",
)
async def call_innovation_tech_radar_scout_subagent(query: str) -> str:
    result = await innovation_tech_radar_scout_subagent.ainvoke({
        "messages": [{"role": "user", "content": query}]
    })

    return result["messages"][-1].content  # -1 because we want the subagent's message
