# PriceScout

A small chatbot that scrapes LLM inference pricing pages and stores the prices in a
SQLite database, so you can ask about and compare costs. It uses MCP with three
servers: a custom scraper server (Firecrawl), a SQLite server and a filesystem
server. An Anthropic model drives the client and decides which tools to call.

## Setup

Needs Python 3.10+, `uv`, and Node.js (for `npx`).

Put your API keys in a `.env` file:

```
ANTHROPIC_API_KEY=...
FIRECRAWL_API_KEY=...
```

Then create the environment and run the client:

```bash
uv venv
source .venv/bin/activate
uv sync
python starter_client.py
```

## Files

- `starter_server.py` - custom MCP server with the two tools `scrape_websites` and `extract_scraped_info`
- `starter_client.py` - the client and chat loop; talks to the LLM and routes tool calls to the MCP servers
- `server_config.json` - which MCP servers to start (llm_inference, sqlite, filesystem)

## Usage

At the `Query:` prompt:

- Scrape the sites:

  `scrape these sites: {'cloudrift': 'https://www.cloudrift.ai/inference', 'deepinfra': 'https://deepinfra.com/pricing', 'fireworks': 'https://fireworks.ai/pricing#serverless-pricing', 'groq': 'https://groq.com/pricing'}`

- Ask a question, for example:

  `Compare cloudrift ai and deepinfra's costs for deepseek v3`

- `show data` - print the prices stored in the database
- `quit` - exit

See `evidence.md` for an example run.
