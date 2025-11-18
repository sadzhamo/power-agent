from langchain.agents import create_agent
from llms import llm
from forecasting_agent import call_forecasting_subagent, forecast_from_category_file

main_agent = create_agent(
    model=llm,
    tools=[call_forecasting_subagent],
    system_prompt="Every question is related ONLY to Arizona",
).with_config({"recursion_limit": 1000})
