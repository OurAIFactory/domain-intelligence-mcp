"""Let an OpenAI model check domains through the Domain Intelligence remote MCP server."""
from openai import OpenAI

client = OpenAI()
resp = client.responses.create(
    model="gpt-5-mini",
    tools=[{"type": "mcp", "server_label": "domain_intelligence",
            "server_url": "https://domainintelligence.mooninc.ai/mcp", "require_approval": "never"}],
    input="Suggest three names for a coffee brand and only keep ones with an available .com",
)
print(resp.output_text)
