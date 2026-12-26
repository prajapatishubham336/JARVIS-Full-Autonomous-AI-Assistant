from .base import BaseAgent

class BrowserAgent(BaseAgent):
    name = "Browser Agent"
    description = "Opens a URL in a controlled Playwright browser session."

    def run(self, task, context=None):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError as exc:
            raise RuntimeError("Install browser automation with: pip install playwright; playwright install chromium") from exc
        url = (context or {}).get("url", "")
        if not url.startswith(("https://", "http://")):
            raise ValueError("Browser task needs an http:// or https:// URL.")
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=20000)
            result = {"url": page.url, "title": page.title(),
                      "text": page.locator("body").inner_text(timeout=5000)[:8000]}
            browser.close()
        return result
