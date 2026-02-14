"""Live scraping test script."""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "."))

from app.scraper import fetch_notices
from app.filters import is_relevant

print("Fetching live notices...")
items = fetch_notices()
print(f"Found {len(items)} items.")

for item in items[:5]:
    print(f"\nID: {item['id']}")
    print(f"Title: {item['title']}")
    print(f"URL: {item['url']}")
    print(f"Relevant? {is_relevant(item)}")
