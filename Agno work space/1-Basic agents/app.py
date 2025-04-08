from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools
import os 
from dotenv import load_dotenv
load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")


agent=Agent(
    model= OpenAIChat(id="gpt-4o"),
    description=" You are an assistant please reply on user query",
    markdown=True,
    tools=[DuckDuckGoTools()]
)

agent.print_response("Tell me the recent sports news that you know", stream=True)