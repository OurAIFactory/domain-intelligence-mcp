"""Let Claude check domains through the Domain Intelligence remote MCP server (MCP connector)."""
import anthropic

client = anthropic.Anthropic()
msg = client.beta.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=1024,
    mcp_servers=[{"type": "url", "url": "https://domainintelligence.mooninc.ai/mcp", "name": "domain-intelligence"}],
    messages=[{"role": "user", "content": "Is moonlaunch.ai available, and where is it cheapest?"}],
    betas=["mcp-client-2025-04-04"],
)
print(msg.content)
