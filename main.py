from agno.agent import Agent
from agno.tools.models.groq import GroqTools

from agno.models.groq import Groq
from dotenv import load_dotenv

from agno.tools.duckduckgo import DuckDuckGoTools
load_dotenv()
#"openai/gpt-oss-120b"
def build_agent():
    return Agent(
        model=Groq(id="qwen/qwen3-32b"),
        tools=[DuckDuckGoTools()],
        markdown=True,
        instructions='You are helping and expert travel agent',
        add_datetime_to_context=True
    
    )
groq_agent=build_agent()

groq_agent.print_response("Is it safe to travel to Dubai")