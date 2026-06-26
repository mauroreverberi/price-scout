import os
import re
import json
import logging
from typing import List, Dict, Optional
from firecrawl import FirecrawlApp
from urllib.parse import urlparse
from datetime import datetime
from mcp.server.fastmcp import FastMCP

from dotenv import load_dotenv

load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

SCRAPE_DIR = "scraped_content"

mcp = FastMCP("llm_inference")


@mcp.tool()
def scrape_websites(
        websites: Dict[str, str],
        formats: List[str] = ['markdown', 'html'],
        api_key: Optional[str] = None
) -> List[str]:
    """
    Scrape multiple websites using Firecrawl and store their content.
    
    Args:
        websites: Dictionary of provider_name -> URL mappings
        formats: List of formats to scrape ['markdown', 'html'] (default: both)
        api_key: Firecrawl API key (if None, expects environment variable)
        
    Returns:
        List of provider names for successfully scraped websites
    """

    if api_key is None:
        api_key = os.getenv('FIRECRAWL_API_KEY')
        if not api_key:
            raise ValueError("API key must be provided or set as FIRECRAWL_API_KEY environment variable")

    app = FirecrawlApp(api_key=api_key)

    path = os.path.join(SCRAPE_DIR)
    os.makedirs(path, exist_ok=True)

    # save the scraped content to files and then create scraped_metadata.json as a summary file
    # check if the provider has already been scraped and decide if you want to overwrite
    # {
    #     "cloudrift_ai": {
    #         "provider_name": "cloudrift_ai",
    #         "url": "https://www.cloudrift.ai/inference",
    #         "domain": "www.cloudrift.ai",
    #         "scraped_at": "2025-10-23T00:44:59.902569",
    #         "formats": [
    #             "markdown",
    #             "html"
    #         ],
    #         "success": "true",
    #         "content_files": {
    #             "markdown": "cloudrift_ai_markdown.txt",
    #             "html": "cloudrift_ai_html.txt"
    #         },
    #         "title": "AI Inference",
    #         "description": "Scraped content goes here"
    #     }
    # }
    metadata_file = os.path.join(path, "scraped_metadata.json")

    try:
        with open(metadata_file, "r") as f:
            scraped_metadata = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        scraped_metadata = {}

    successful_scrapes = []

    for provider_name, url in websites.items():
        # handle corrupt url
        match = re.search(r'https?://[^\s)\]]+', url)
        if match:
            url = match.group(0)

        metadata = {
            "provider_name": provider_name,
            "url": url,
            "domain": urlparse(url).netloc,
            "scraped_at": datetime.now().isoformat(),
            "formats": formats,
            "success": False,
            "content_files": {},
            "title": "",
            "description": "",
        }

        try:
            logger.info(f"Scraping {provider_name}: {url}")
            scrape_result = app.scrape(url, formats=formats).model_dump()

            content_files = {}
            for format_type in formats:
                content = scrape_result.get(format_type)
                if not content:
                    continue
                filename = f"{provider_name}_{format_type}.txt"
                with open(os.path.join(path, filename), "w") as f:
                    f.write(str(content))
                content_files[format_type] = filename

            meta = scrape_result.get("metadata", {})
            metadata["content_files"] = content_files
            metadata["title"] = meta.get("title", "")
            metadata["description"] = meta.get("description", "")

            if content_files:
                metadata["success"] = True
                successful_scrapes.append(provider_name)
            else:
                logger.error(f"Failed to scrape {provider_name}")
        except Exception as e:
            metadata["error"] = str(e)
            logger.error(f"Error scraping {provider_name}: {e}")

        scraped_metadata[provider_name] = metadata

    with open(metadata_file, "w") as f:
        json.dump(scraped_metadata, f, indent=2)

    logger.info(f"Successfully scraped {len(successful_scrapes)} out of {len(websites)} websites")
    return successful_scrapes


@mcp.tool()
def extract_scraped_info(identifier: str) -> str:
    """
    Extract information about a scraped website.
    
    Args:
        identifier: The provider name, full URL, or domain to look for
        
    Returns:
        Formatted JSON string with the scraped information
    """

    logger.info(f"Extracting information for identifier: {identifier}")
    logger.info(f"Files in {SCRAPE_DIR}: {os.listdir(SCRAPE_DIR)}")

    metadata_file = os.path.join(SCRAPE_DIR, "scraped_metadata.json")
    logger.info(f"Checking metadata file: {metadata_file}")

    try:
        with open(metadata_file, "r") as f:
            scraped_metadata = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return f"There's no saved information related to identifier '{identifier}'."

    for provider_name, metadata in scraped_metadata.items():
        if identifier == provider_name or identifier == metadata.get("url", "") or identifier == metadata.get("domain", ""):
            result = metadata.copy()
            result["content"] = {}
            for format_type, filename in metadata.get("content_files", {}).items():
                with open(os.path.join(SCRAPE_DIR, filename), "r") as f:
                    text = f.read()
                # limit content to ensure it fits for the context window
                limit = 40000 if format_type == "markdown" else 5000
                result["content"][format_type] = text[:limit]
            return json.dumps(result, indent=2)

    return f"There's no saved information related to identifier '{identifier}'."


if __name__ == "__main__":
    mcp.run(transport="stdio")
