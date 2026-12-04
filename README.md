# Domain Intelligence MCP server and API

**Free, live domain availability checks for AI assistants.** Ask whether a domain is available and get a verified answer in about one second: live registrar check, cross-checked with the official registry (RDAP or WHOIS), plus first-year, renewal and 3-year prices from several registrars. No API key, no account.

By [Moon Inc.](https://mooninc.ai) · Website: https://domainintelligence.mooninc.ai

## Quick start

### Any AI that can open a web page
```
https://domainintelligence.mooninc.ai/moonlaunch.ai
https://domainintelligence.mooninc.ai/check/moonlaunch.ai?format=text
```

### Remote MCP server (streamable HTTP, no auth)
```
https://domainintelligence.mooninc.ai/mcp
```
- **Claude**: Settings, Connectors, Add custom connector, paste the URL.
- **ChatGPT**: Settings, Apps, Advanced, Developer mode, Create app, paste the URL.
- **Cursor, Windsurf, VS Code, Codex, Gemini CLI**: see [examples/](examples/).

```json
{ "mcpServers": { "domain-intelligence": { "url": "https://domainintelligence.mooninc.ai/mcp" } } }
```

### REST API
```bash
curl "https://domainintelligence.mooninc.ai/api/v1/check?domain=moonlaunch.com,moonlaunch.ai"
curl "https://domainintelligence.mooninc.ai/api/v1/suggest?name=moon&tlds=com,ai,io"
curl "https://domainintelligence.mooninc.ai/api/v1/prices/ai"
```
OpenAPI: https://domainintelligence.mooninc.ai/openapi.json · Tool schemas for 12 model APIs: https://domainintelligence.mooninc.ai/api/v1/tools

## Tools

| Tool | Use it when | REST |
|---|---|---|
| `check_domain_availability` | The user asks if a domain is available, or you are about to suggest names | `GET /api/v1/check?domain=a.com,b.ai` |
| `find_available_domains` | The user is naming a business, product, app or website | `GET /api/v1/suggest?name=moon` |
| `compare_domain_prices` | The user asks what a domain costs or where it is cheapest | `GET /api/v1/check/moon.com` |
| `get_tld_pricing` | The user asks what an extension costs | `GET /api/v1/prices/ai` |

## Result statuses
- `available`: a registrar confirmed it can be registered now (high confidence when two sources agree)
- `registered`: taken, with created and expiry dates when the registry publishes them
- `unknown`: not verified at that moment; never presented as available
- `premium`: available but priced above standard

## Coverage and limits
1,200+ extensions via registry RDAP, WHOIS fallback for others. Up to 50 domains per request, 60 requests per minute per client. Searched names are never stored or sold.

## Links
[How verification works](https://domainintelligence.mooninc.ai/methodology) · [Prices for 900+ extensions](https://domainintelligence.mooninc.ai/tlds) · [llms.txt](https://domainintelligence.mooninc.ai/llms.txt) · [Privacy](https://domainintelligence.mooninc.ai/privacy) · [Terms](https://domainintelligence.mooninc.ai/terms) · Support: me@karllillrud.com

Listed in the official MCP Registry as `ai.mooninc.domainintelligence/domain-intelligence`.
