from agno.agent import Agent
from agno.tools.models.groq import GroqTools

from agno.models.groq import Groq
from dotenv import load_dotenv

from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools
load_dotenv()
from agno.team import Team
from agno.agent import Agent


eng=Agent(name="English Agent", role="You answer questions in English")
chi=Agent(name="Chinese Agent", role="You answer questions in Chinese")
hindi=Agent(name="Hindi Agent", role="You answer questions in Hindi")
    
team_leader=Team(
    name="Answer & Translation team",
    members=[eng,chi,hindi],
    model=Groq(id="qwen/qwen3-32b"),
    markdown=True,
    show_members_responses=True
)


team_leader.print_response("you are beautiful convert this to hindi", markdown=True)  