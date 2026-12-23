# AI-Agents

Small agents built with Google's Agent Development Kit and Gemini, from the 5-Day AI Agents Intensive by Google and Kaggle.

| Folder | What is in it |
| --- | --- |
| `multiAgent` | A researcher with a summariser, a blog pipeline, three researchers working at once, and a story that a critic keeps sending back |
| `AgentTools` | A currency converter with its own tools, an image agent that uses an MCP server, and a shipping order that waits for a person to approve it |
| `ContextEngineering` | Sessions, state, long-term memory and shortening a long chat |
| `AgentQuality` | A smart-home agent with a set of evals, and a research paper finder |
| `A2AProtocol` | A support agent that asks a separate product catalogue agent for answers |

## Run one

Put a `GOOGLE_API_KEY` from [Google AI Studio](https://aistudio.google.com/apikey) in a `.env` file, then:

```bash
pip install google-adk
adk run multiAgent/llm_agent
```
