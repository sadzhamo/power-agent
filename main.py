from llms import llm
from deepagents import create_deep_agent
from web_researcher import web_search
from forecaster import list_available_categories, list_category_files, forecast_from_category_file
from prompts import WEB_RESEARCHER_PROMPT, WEB_RESEARCHER_DESCRIPTION, FORECASTER_PROMPT, FORECASTER_DESCRIPTION, \
    HEALTH_ASSESSOR_PROMPT, HEALTH_ASSESSOR_DESCRIPTION, INNOVATION_SCOUT_PROMPT, INNOVATION_SCOUT_DESCRIPTION

subagents = [
    {
        "name": "forecaster",
        "description": FORECASTER_DESCRIPTION,
        "system_prompt": FORECASTER_PROMPT,
        "tools": [list_available_categories, list_category_files, forecast_from_category_file],
    },
    {
        "name": "health-assessor",
        "description": HEALTH_ASSESSOR_DESCRIPTION,
        "system_prompt": HEALTH_ASSESSOR_PROMPT,
        "tools": [],
    },
    {
        "name": "innovation-scout",
        "description": INNOVATION_SCOUT_DESCRIPTION,
        "system_prompt": INNOVATION_SCOUT_PROMPT,
        "tools": [],
    },
    {
        "name": "web-researcher",
        "description": WEB_RESEARCHER_DESCRIPTION,
        "system_prompt": WEB_RESEARCHER_PROMPT,
        "tools": [web_search],
    },
]

agent = create_deep_agent(model=llm,
                          system_prompt='''All questions and tasks relate ONLY to Arizona. Use sub-agents for specialized tasks when beneficial. Do not ask the user follow-up questions — if information is missing, proceed using reasonable defaults.''',
                          subagents=subagents)
