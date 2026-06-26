# Evidence

Output from running the finished project (`python starter_client.py`) with the test prompts from the README. The client connects to the three MCP servers (the `llm_inference` scraper, `sqlite` and `filesystem`).

## Test 1 - Scraping

Prompt: `scrape these sites: {'cloudrift': 'https://www.cloudrift.ai/inference', 'deepinfra': 'https://deepinfra.com/pricing', 'fireworks': 'https://fireworks.ai/pricing#serverless-pricing', 'groq': 'https://groq.com/pricing'}`

All four sites were scraped ("Successfully scraped 4 out of 4 websites").

```text
(mcp-project) mauroreverberi@Mauros-MacBook-Pro-2 price-scout % python starter_client.py
2026-06-26 14:35:40,803 - INFO - ✓ Server 'llm_inference' initialized
2026-06-26 14:35:41,185 - INFO - ✓ Server 'sqlite' initialized
Secure MCP Filesystem Server running on stdio
2026-06-26 14:35:42,131 - INFO - ✓ Server 'filesystem' initialized
Client does not support MCP Roots, using allowed directories set from server args: [ '/Users/mauroreverberi/Dev/python/submit/price-scout' ]
2026-06-26 14:35:42,138 - INFO - Executing write_query...
2026-06-26 14:35:42,141 - INFO - ✓ Data extraction tables initialized

Connected to 3 server(s)
Available tools: ['scrape_websites', 'extract_scraped_info', 'read_query', 'write_query', 'create_table', 'list_tables', 'describe_table', 'append_insight', 'read_file', 'read_text_file', 'read_media_file', 'read_multiple_files', 'write_file', 'edit_file', 'create_directory', 'list_directory', 'list_directory_with_sizes', 'directory_tree', 'move_file', 'search_files', 'get_file_info', 'list_allowed_directories']
Data extraction enabled

MCP Chatbot with Data Extraction Started!
Type your queries, 'show data' to view stored data, or 'quit' to exit.

Query: scrape these sites: {'cloudrift': 'https://www.cloudrift.ai/inference', 'deepinfra': 'https://deepinfra.com/pricing', 'fireworks': 'https://fireworks.ai/pricing#serverless-pricing', 'groq': 'https://groq.com/pricing'}
2026-06-26 14:35:50,110 - INFO - HTTP Request: POST https://claude.vocareum.com/v1/messages "HTTP/1.1 200 OK"
I'll scrape these websites for you.
2026-06-26 14:35:50,125 - INFO - Executing scrape_websites...
2026-06-26 14:35:50,127 - __main__ - INFO - Scraping cloudrift: https://www.cloudrift.ai/inference
2026-06-26 14:35:50,819 - __main__ - INFO - Scraping deepinfra: https://deepinfra.com/pricing
2026-06-26 14:35:51,804 - __main__ - INFO - Scraping fireworks: https://fireworks.ai/pricing#serverless-pricing
2026-06-26 14:35:52,495 - __main__ - INFO - Scraping groq: https://groq.com/pricing
2026-06-26 14:35:53,187 - __main__ - INFO - Successfully scraped 4 out of 4 websites
2026-06-26 14:35:56,856 - INFO - HTTP Request: POST https://claude.vocareum.com/v1/messages "HTTP/1.1 200 OK"
Great! I've successfully scraped all four websites:

1. **cloudrift** - https://www.cloudrift.ai/inference
2. **deepinfra** - https://deepinfra.com/pricing
3. **fireworks** - https://fireworks.ai/pricing#serverless-pricing
4. **groq** - https://groq.com/pricing

All websites have been scraped and their content has been stored in both markdown and HTML formats. You can now use the `extract_scraped_info` function with any of these provider names (cloudrift, deepinfra, fireworks, or groq) to retrieve and analyze the scraped content.
2026-06-26 14:35:58,886 - INFO - HTTP Request: POST https://claude.vocareum.com/v1/messages "HTTP/1.1 200 OK"
2026-06-26 14:35:58,888 - INFO - Stored 0 pricing plans
```

## Test 2 - Comparison

Prompt: `Compare cloudrift ai and deepinfra's costs for deepseek v3`

The bot scrapes both sites, reads the content with `extract_scraped_info` and gives a full answer. The prices it found in the answer are stored (5 plans).

```text
Query: Compare cloudrift ai and deepinfra's costs for deepseek v3
2026-06-26 14:38:05,767 - INFO - HTTP Request: POST https://claude.vocareum.com/v1/messages "HTTP/1.1 200 OK"
I'll help you compare the costs for DeepSeek V3 between Cloudrift AI and DeepInfra. Let me scrape their pricing information.
2026-06-26 14:38:05,769 - INFO - Executing scrape_websites...
2026-06-26 14:38:05,771 - __main__ - INFO - Scraping cloudrift: https://cloudrift.ai
2026-06-26 14:38:06,722 - __main__ - INFO - Scraping deepinfra: https://deepinfra.com
2026-06-26 14:38:07,712 - __main__ - INFO - Successfully scraped 2 out of 2 websites
2026-06-26 14:38:11,424 - INFO - HTTP Request: POST https://claude.vocareum.com/v1/messages "HTTP/1.1 200 OK"
Now let me extract the scraped information from both providers:
2026-06-26 14:38:11,425 - INFO - Executing extract_scraped_info...
2026-06-26 14:38:11,427 - __main__ - INFO - Extracting information for identifier: cloudrift
2026-06-26 14:38:13,997 - INFO - Executing extract_scraped_info...
2026-06-26 14:38:14,000 - __main__ - INFO - Extracting information for identifier: deepinfra
2026-06-26 14:38:19,293 - INFO - HTTP Request: POST https://claude.vocareum.com/v1/messages "HTTP/1.1 200 OK"
I can see pricing information from DeepInfra's homepage. Now let me search their pricing pages for more specific DeepSeek V3 information.
2026-06-26 14:38:19,295 - INFO - Executing scrape_websites...
2026-06-26 14:38:19,298 - __main__ - INFO - Scraping deepinfra_pricing: https://deepinfra.com/pricing
2026-06-26 14:38:20,286 - __main__ - INFO - Scraping deepinfra_deepseek: https://deepinfra.com/deepseek-ai
2026-06-26 14:38:20,916 - __main__ - INFO - Successfully scraped 2 out of 2 websites
2026-06-26 14:38:24,106 - INFO - HTTP Request: POST https://claude.vocareum.com/v1/messages "HTTP/1.1 200 OK"
2026-06-26 14:38:24,108 - INFO - Executing extract_scraped_info...
2026-06-26 14:38:24,111 - __main__ - INFO - Extracting information for identifier: deepinfra_pricing
2026-06-26 14:38:28,526 - INFO - HTTP Request: POST https://claude.vocareum.com/v1/messages "HTTP/1.1 200 OK"
Perfect! I found the DeepSeek V3 pricing from DeepInfra.

Based on the scraped data, here's what I found:

## **Cost Comparison: DeepSeek V3 on CloudRift AI vs DeepInfra**

### **DeepInfra Pricing** ✅

DeepInfra has clear pricing for DeepSeek V3:

| Model | Context | Input Price | Output Price |
|-------|---------|-------------|--------------|
| **DeepSeek-V3** | 160k tokens | **$0.32** per 1M tokens | **$0.89** per 1M tokens |

DeepInfra also offers several newer versions:
- **DeepSeek-V3.2**: $0.26/M input ($0.13 cached) • $0.38/M output
- **DeepSeek-V3.1**: $0.21/M input ($0.13 cached) • $0.79/M output
- **DeepSeek-V3-0324**: $0.20/M input ($0.135 cached) • $0.77/M output

### **CloudRift AI Pricing** ⚠️

From the scraped data, I found that CloudRift mentions:
- They offer **pay-per-token pricing** for their inference service
- Example shown: **Qwen3.5-35b-a3b** at **$0.16/M input** and **$1.30/M output**
- However, **I could not find specific pricing for DeepSeek V3** on their website

CloudRift appears to be more focused on:
- **Enterprise GPU infrastructure** (on-premise/sovereign AI deployments)
- **GPU rentals** (H100 at $2.50/hr, H200 at $3.20/hr, etc.)
- **White-label platforms** for sovereign AI operators

### **Recommendation:**

- **For DeepSeek V3 inference**: **DeepInfra is your clear choice** with transparent pricing at $0.32/$0.89 per million tokens
- **For running your own DeepSeek V3 deployment**: CloudRift might be an option via their GPU rental service, but you'd need to contact them for custom pricing

2026-06-26 14:38:52,216 - INFO - HTTP Request: POST https://claude.vocareum.com/v1/messages "HTTP/1.1 200 OK"
2026-06-26 14:38:52,218 - INFO - Executing write_query...
2026-06-26 14:38:52,224 - INFO - Executing write_query...
2026-06-26 14:38:52,226 - INFO - Executing write_query...
2026-06-26 14:38:52,228 - INFO - Executing write_query...
2026-06-26 14:38:52,230 - INFO - Executing write_query...
2026-06-26 14:38:52,232 - INFO - Stored 5 pricing plans
```

## Test 3 - show data

Prompt: `show data`

Reads the stored rows back from the SQLite database and prints them.

```text
Query: show data
2026-06-26 14:38:59,463 - INFO - Executing read_query...

Recently Stored Data:
==================================================
Pricing Plans:
  • DeepInfra: DeepSeek-V3 - Input Token $0.32, Output Token $0.89
  • DeepInfra: DeepSeek-V3.2 - Input Token $0.26, Output Token $0.38
  • DeepInfra: DeepSeek-V3.1 - Input Token $0.21, Output Token $0.79
  • DeepInfra: DeepSeek-V3-0324 - Input Token $0.2, Output Token $0.77
  • CloudRift AI: Qwen3.5-35b-a3b - Input Token $0.16, Output Token $1.3
==================================================
```
