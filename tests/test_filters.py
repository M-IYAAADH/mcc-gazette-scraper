"""Tests for Filters."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.config import REQUIRED_TYPES, ENABLE_TYPE_FILTER
from app.filters import is_relevant


def test_filters_relevant():
    item = {"raw_text": "This is a Bid notice"}
    assert is_relevant(item)


def test_filters_irrelevant():
    item = {"raw_text": "Just a general announcement"}
    assert not is_relevant(item)


def test_filters_dhivehi():
    item = {"raw_text": "މިއީ ބީލަން އިއުލާނެކެވެ"}
    assert is_relevant(item)

def test_filters_case_insensitive():
    item = {"raw_text": "this is a tender notice"}
    assert is_relevant(item)
