from agno.agent import Agent
from agno.tools.models.groq import GroqTools

from agno.models.groq import Groq
from dotenv import load_dotenv

from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools
load_dotenv()
#"openai/gpt-oss-120b"
def build_agent():
    return Agent(
        model=Groq(id="qwen/qwen3-32b"),
        tools=[YFinanceTools(),DuckDuckGoTools()],
        markdown=True,
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
        instructions=["use given tools when possible,Format your response using markdown and use tables to display data where possible.use given tools when possible"],

        add_datetime_to_context=True
    
    )
groq_agent=build_agent()

groq_agent.print_response("Share the NVDA stock price and analyst recommendations", markdown=True)