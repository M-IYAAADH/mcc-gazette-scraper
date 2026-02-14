"""Probe the raw HTML of the Gazette page to see CSS structure."""
import requests
from bs4 import BeautifulSoup

r = requests.get(
    "https://www.gazette.gov.mv/iulaan?office=secretariat-of-the-male-city-council",
    timeout=15,
)
soup = BeautifulSoup(r.text, "html.parser")

# Find the main content area
# Write key structural elements to file
out = []
out.append(f"Status: {r.status_code}")
out.append(f"Title: {soup.title.string if soup.title else 'N/A'}")
out.append("")

# Find all links to /iulaan/DIGITS
import re
links = soup.find_all("a", href=re.compile(r"/iulaan/\d+$"))
out.append(f"Found {len(links)} notice links")
out.append("")

# Show first few links and their parent structure
for i, link in enumerate(links[:6]):
    out.append(f"--- Link {i+1} ---")
    out.append(f"  href: {link['href']}")
    out.append(f"  text: {link.text.strip()[:100]}")
    out.append(f"  tag: {link.name}")
    out.append(f"  class: {link.get('class')}")
    parent = link.parent
    if parent:
        out.append(f"  parent tag: {parent.name}, class: {parent.get('class')}")
        gparent = parent.parent
        if gparent:
            out.append(f"  grandparent tag: {gparent.name}, class: {gparent.get('class')}")
            ggparent = gparent.parent
            if ggparent:
                out.append(f"  ggparent tag: {ggparent.name}, class: {ggparent.get('class')}")
    out.append("")

# Look for notice card / container pattern
out.append("=== Looking for card containers ===")
# Try common patterns
for selector in [".card", ".announcement", ".iulaan", ".listing", ".atoll-item", 
                 "article", ".item", ".notice", ".row .col"]:
    found = soup.select(selector)
    if found:
        out.append(f"  {selector}: {len(found)} matches")

# Show raw HTML of the first notice block
out.append("\n=== Raw HTML of first notice link's grandparent ===")
first_link = links[0] if links else None
if first_link:
    # Go up to find the container
    current = first_link
    for _ in range(5):
        current = current.parent
        if current is None:
            break
    if current:
        out.append(str(current)[:3000])

with open("_html_probe.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print("Done - see _html_probe.txt")
