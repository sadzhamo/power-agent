from langchain.agents import create_agent
from llms import llm
from prompts import WEB_RESEARCHER_PROMPT
import asyncio
import aiohttp
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from prompts import WEB_RESEARCHER_DESCRIPTION
from langchain.tools import tool
from utils import fetch

duckduckgo = DuckDuckGoSearchAPIWrapper(region="us-en")


@tool(name_or_callable="web_search", description="web search")
async def web_search(query: str) -> str:
    search_result = duckduckgo.results(query, max_results=5, source='text')
    urls = [sr['link'] for sr in search_result]
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(*(fetch(session, url) for url in urls))
        return '\n\n'.join(results)


web_researcher_subagent = create_agent(
    model=llm,
    system_prompt=WEB_RESEARCHER_PROMPT,
    tools=[web_search]
)


@tool(
    name_or_callable="web_researcher_subagent",
    description=WEB_RESEARCHER_DESCRIPTION,
)
async def call_web_researcher_subagent(query: str) -> str:
    result = await web_researcher_subagent.ainvoke({
        "messages": [{"role": "user", "content": query}]
    })

    return result["messages"][-1].content  # -1 because we want the subagent's message
