import asyncio
import aiohttp
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from utils import fetch
from langchain.tools import tool

duckduckgo = DuckDuckGoSearchAPIWrapper(region="us-en")


@tool(name_or_callable="web_search_tool",
      description="Performs real-time internet searches to retrieve current, authoritative information from reputable"
                  " sources. Useful for fact-checking, gathering recent data, scanning news, and surfacing documents"
                  " or resources relevant to a query.")
async def web_search(query: str) -> str:
    search_result = duckduckgo.results(query, max_results=5, source='text')
    urls = [sr['link'] for sr in search_result]
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(*(fetch(session, url) for url in urls))
        return '\n\n'.join(results)
