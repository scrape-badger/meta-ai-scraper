"""List assistant modes with the ScrapeBadger Meta AI Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/models.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/meta-ai/list-models
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/meta-ai/models",
    headers={"X-API-Key": API_KEY},
    params={
        "country": "US",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
