from langchain.agents import AgentExecutor, create_react_agent
from langchain_community.utilities import SerpAPIWrapper
from langchain_google_genai import GoogleGenerativeAI
from langchain import hub
from langchain.tools import Tool

from prompts.information_gatherer_prompt import INFORMATION_GATHERER_PROMPT


def search_function(query: str):
    """
    Wrapper function to call SerpAPI search.
    """
    serp = SerpAPIWrapper()
    return serp.run(query)


def create_information_gatherer_agent():
    """
    Creates an agent that gathers information about a song or artist.
    """

    # The LLM (Gemini)
    llm = GoogleGenerativeAI(model="gemini-pro")

    # Properly wrapped SerpAPI tool
    search_tool = Tool(
        name="google_search",
        description="Performs Google search using SerpAPI and returns structured results.",
        func=search_function
    )

    tools = [search_tool]

    # Load the ReAct prompt
    prompt = hub.pull("hwchase17/react").partial(
        instructions=INFORMATION_GATHERER_PROMPT
    )

    # Create the agent
    agent = create_react_agent(llm, tools, prompt)

    return AgentExecutor(agent=agent, tools=tools, verbose=True)

