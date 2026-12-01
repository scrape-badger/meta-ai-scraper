#!/usr/bin/env bash
# List assistant modes with the ScrapeBadger Meta AI Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/models.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/meta-ai/list-models

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/meta-ai/models" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'country=US'
