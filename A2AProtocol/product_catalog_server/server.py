import uvicorn
from google.adk.agents import LlmAgent
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from google.adk.models.google_llm import Gemini
from google.adk.tools.function_tool import FunctionTool
from google.genai import types

retry_config = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504],
)

def get_product_info(product_name: str) -> str:
    """Get product information for a given product."""
    product_catalog = {
        "iphone 15 pro": "iPhone 15 Pro, $999, Low Stock (8 units)",
        "samsung galaxy s24": "Samsung Galaxy S24, $799, In Stock (31 units)",
        "dell xps 15": "Dell XPS 15, $1,299, 16GB RAM, 512GB SSD",
        "macbook pro 14": "MacBook Pro 14, $1,999, M3 Pro chip",
        "sony wh-1000xm5": "Sony WH-1000XM5, $399, Noise Canceling",
        "ipad air": "iPad Air, $599, 10.9-inch display",
    }

    key = product_name.lower().strip()
    return product_catalog.get(
        key,
        f"Unknown product '{product_name}'. Try: {', '.join(product_catalog.keys())}"
    )

get_product_info_tool = FunctionTool(get_product_info)

product_catalog_agent = LlmAgent(
    name="product_catalog_agent",
    model=Gemini(model="gemini-2.5-flash-lite", retry_options=retry_config),
    instruction="Use get_product_info tool to fetch product details.",
    tools=[get_product_info_tool],
)

# Convert to A2A app
app = to_a2a(product_catalog_agent, port=8001)

if __name__ == "__main__":
    print("Starting Product Catalog A2A Server on http://localhost:8001")
    uvicorn.run(app, host="0.0.0.0", port=8001)
