from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent, AGENT_CARD_WELL_KNOWN_PATH
from google.adk.tools.agent_tool import AgentTool
from google.genai import types

retry_config = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504],
)

# Remote Agent (A2A)
remote_catalog_agent = RemoteA2aAgent(
    name="remote_product_catalog_agent",
    description="Remote product catalog exposed via A2A",
    agent_card=f"http://localhost:8001{AGENT_CARD_WELL_KNOWN_PATH}",
)

# Root Agent
root_agent = LlmAgent(
    name="customer_support_agent",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    instruction="""
        You are a customer support agent.
        
        ALWAYS use the remote product catalog agent (via AgentTool)
        to answer any product-related question.
        
        Never guess. Never answer from your own knowledge.
    """,
    tools=[AgentTool(remote_catalog_agent)],
)
