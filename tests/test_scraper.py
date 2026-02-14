"""Tests for Scraper (mocked)."""

import sys
import os
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.scraper import fetch_notices


@patch("requests.get")
def test_fetch_notices(mock_get):
    mock_html = """
    <html>
        <body>
            <div class="items">
                <a href="/iulaan/123456" class="iulaan-title">Test Bid</a>
            </div>
            <div class="items">
                <a href="/iulaan/789012" class="iulaan-title">Another Notice</a>
            </div>
        </body>
    </html>
    """
    mock_resp = MagicMock()
    mock_resp.text = mock_html
    mock_resp.status_code = 200
    mock_get.return_value = mock_resp

    items = fetch_notices()
    assert len(items) == 2
    assert items[0]["id"] == "123456"
    assert items[0]["title"] == "Test Bid"
    assert items[0]["url"] == "https://www.gazette.gov.mv/iulaan/123456"
