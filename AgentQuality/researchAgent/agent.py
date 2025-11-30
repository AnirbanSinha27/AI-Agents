from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from google.adk.tools.agent_tool import AgentTool
from google.adk.tools.google_search_tool import google_search
from google.genai import types
from typing import List

# Retry config
retry_config = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504],
)

# ------ Tool with incorrect datatype on purpose (for exercise) ------
def count_papers(papers: List[str]):
    """
    This function counts the number of papers in a list of strings.
    Args:
      papers: Should be a list of strings, but intentionally typed as str.
    Returns:
      The number of papers in the list.
    """
    return len(papers)


# ------ Sub-agent: Google Search Agent ------
google_search_agent = LlmAgent(
    name="google_search_agent",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    description="Searches for information using Google search.",
    instruction=(
        "Use the google_search tool to find information on the topic. "
        "Return the raw search results. "
        "If the user asks for papers, give the list of papers, not summaries."
    ),
    tools=[google_search],
)

# ------ Root agent ------
root_agent = LlmAgent(
    name="research_paper_finder_agent",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    instruction="""
    Your task is to find research papers and count them.

    Steps you MUST follow:
    1) Use the 'google_search_agent' to find research papers.
    2) Pass the list of papers to the 'count_papers' tool.
    3) Return both the list and the count.
    """,
    tools=[AgentTool(agent=google_search_agent), count_papers],
)
