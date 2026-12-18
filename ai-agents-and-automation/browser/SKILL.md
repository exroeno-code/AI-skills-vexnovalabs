---
name: browser
description: Automate real browsers with Playwright for testing, page inspection,
  screenshots, and browser workflows.
metadata: {}
---
# Skill: Browser Execution

Automate a real browser for web testing using Playwright (Python).

## Usage
import asyncio
from playwright.async_api import async_playwright

async def run(url: str):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()
        page.on("response", lambda r: print(f"[{r.status}] {r.url}"))
        page.on("console", lambda m: print(f"[console:{m.type}] {m.text}"))
        await page.goto(url, wait_until="networkidle")
        await page.screenshot(path="shot.png", full_page=True)
        content = await page.content()
        await browser.close()
        return content

## Patterns
- Forms: page.fill('input[name=email]', value); page.click('button[type=submit]')
- Headers/UA: browser.new_context(user_agent="...", extra_http_headers={...})
- Sessions: context.storage_state(path="state.json")
- Tampering: page.route("**/*", handler)

## Rules
- Only targets in the declared scope for this session
- Save evidence to .\evidence\
