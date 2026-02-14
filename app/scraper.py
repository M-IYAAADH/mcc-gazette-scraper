"""Web scraper for the Maldives Gazette using BeautifulSoup."""

from __future__ import annotations

import re
from typing import Any
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from app import config
from app.logger import get_logger

log = get_logger(__name__)


def _extract_id(href: str) -> str | None:
    """Extract numeric ID from /iulaan/123456 URL."""
    match = re.search(r"/iulaan/(\d+)", href)
    return match.group(1) if match else None


def fetch_notices() -> list[dict[str, Any]]:
    """Scrape the Gazette/iulaan page for notices.
    
    Returns a list of dicts:
    {
        "id": "123456",
        "title": "...",
        "url": "https://...",
        "type": "...",  # if extractable
        "raw_text": "..."  # entire card text for keyword search
    }
    """
    url = config.GAZETTE_URL
    headers = {"User-Agent": config.USER_AGENT}
    
    log.debug("Fetching %s", url)
    try:
        resp = requests.get(url, headers=headers, timeout=20)
        resp.raise_for_status()
    except Exception as e:
        log.error("Failed to fetch Gazette page: %s", e)
        return []

    soup = BeautifulSoup(resp.text, "html.parser")
    items = []
    
    # Locate all notice items. Based on probe, they are in div.bordered.items
    # Or generically look for links with /iulaan/DIGITS inside items-list
    
    # Strategy: Find all 'a' tags with href matching /iulaan/\d+ that have class 'iulaan-title'
    links = soup.find_all("a", class_="iulaan-title", href=re.compile(r"/iulaan/\d+"))
    
    log.info("Found %d notice links on page", len(links))
    
    for link in links:
        href = link.get("href")
        nid = _extract_id(href)
        if not nid:
            continue
            
        full_url = urljoin("https://www.gazette.gov.mv", href)
        title = link.get_text(strip=True)
        
        # Try to find the container to extract more info (like type)
        # Usually: a.iulaan-title -> div -> div.items
        container = link.find_parent("div", class_="items")
        raw_text = container.get_text(" ", strip=True) if container else title
        
        # Try to extract "Type" (e.g. Beelan) from sibling elements if possible
        # This is heuristics-based; often it's in a nearby link or span
        # For now, we rely on raw_text for filtering
        
        items.append({
            "id": nid,
            "title": title,
            "url": full_url,
            "raw_text": raw_text
        })
        
    return items
