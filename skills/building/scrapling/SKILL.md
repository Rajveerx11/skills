---
name: scrapling
description: Scrape, crawl, or extract websites with Scrapling, including JavaScript rendering and adaptive selectors.
---

# Scrapling

Scrapling is a Python web-scraping and browser-automation framework. Its parser can relocate elements after site changes; its fetchers support browser impersonation, JavaScript rendering, and anti-bot-aware retrieval; its spider framework supports concurrent crawls.

Requires Python 3.10+ and a locally installed Scrapling package.

## When to Use

Use this skill when asked to scrape, crawl, or extract structured data from websites; write a Scrapling fetcher or spider; render JavaScript before extraction; or make selectors resilient to site changes. Respect site terms, robots directives, rate limits, privacy, and applicable law. Do not bypass access controls or authentication without authorization.

## CLI Usage

Use the lightest fetcher that satisfies the site:

```bash
scrapling extract get "https://example.com" page.md
scrapling extract fetch "https://example.com" app_data.json
scrapling extract stealthy-fetch "https://example.com" protected_page.md
```

- `get` (`Fetcher.get`): basic websites, blogs, APIs, and lightweight HTTP fetching with browser impersonation.
- `fetch` (`DynamicFetcher.fetch`): JavaScript-rendered pages and dynamic single-page applications.
- `stealthy-fetch` (`StealthyFetcher.fetch`): authorized retrieval when ordinary fetching is blocked by bot defenses.

## Python API Patterns

### Basic HTTP Fetch and Parse

```python
from scrapling.fetchers import Fetcher

response = Fetcher.get("https://example.com")
title = response.css("h1::text").get()
links = response.css("a::attr(href)").getall()
```

### JavaScript or Stealth Browser

```python
from scrapling.fetchers import StealthyFetcher

response = StealthyFetcher.fetch("https://example.com", headless=True)
data = response.css(".item::text").getall()
```

### Adaptive Selectors

```python
from scrapling.fetchers import StealthyFetcher

StealthyFetcher.adaptive = True
response = StealthyFetcher.fetch("https://example.com", headless=True)
products = response.css(".product", auto_save=True)  # Save signatures initially.
products = response.css(".product", adaptive=True)   # Relocate after DOM changes.
```

### Concurrent Spider

```python
from scrapling.spiders import Spider, Response


class MySpider(Spider):
    name = "demo"
    start_urls = ["https://quotes.toscrape.com/"]

    async def parse(self, response: Response):
        for item in response.css(".quote"):
            yield {
                "text": item.css(".text::text").get(),
                "author": item.css(".author::text").get(),
            }


MySpider().start()
```

## Procedure

1. Confirm target scope, allowed pages, output schema, and request-rate constraints.
2. Inspect whether plain HTTP retrieval works; use dynamic or stealth fetching only when required.
3. Extract a small representative sample and validate selectors, encoding, pagination, and missing fields.
4. Add concurrency, retries, proxy rotation, or adaptive selectors only after the sample is correct.
5. Save source URLs and collection timestamps with records when provenance matters.

## Verification

- Compare extracted record counts and required fields against representative pages.
- Re-run selectors against at least one structurally different page or saved fixture.
- Confirm rate limits, retry bounds, and crawl scope prevent accidental over-collection.

<!-- skill-evolver:adaptive-start -->
## Adaptive excellence

- Optimize for: accurate, reproducible, authorized extraction with the least complex fetcher that works
- Freedom: Medium. Adapt fetcher, selectors, concurrency, and output format; preserve authorization, site boundaries, rate limits, provenance, and data minimization.
- Autonomy: inspect the target and environment first, infer low-risk extraction details, validate a small sample, then scale. Ask only when scope, authorization, or output requirements materially change risk.
- Quality gate: required fields are correct on representative pages; selectors tolerate expected variation; retries, rate limits, scope, and provenance are explicit. Revise once when any gate is weak.
- Learning: record only verified selector failures, site-structure changes, and explicit output corrections. Never generalize from one transient block or silent completion.
<!-- skill-evolver:adaptive-end -->
