#!/usr/bin/env python3
"""Render all .page sections (1080x1440) in an HTML file to crisp PNG images using Playwright + Chrome."""
import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

def main():
    if len(sys.argv) < 3:
        print("Usage: render_pages.py <input.html> <output_dir>")
        sys.exit(1)

    html_path = Path(sys.argv[1]).resolve()
    out_dir = Path(sys.argv[2]).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            headless=True,
            args=["--no-sandbox", "--disable-gpu"]
        )
        page = browser.new_page(
            viewport={"width": 1080, "height": 1440},
            device_scale_factor=2
        )
        page.goto(f"file://{html_path}", wait_until="networkidle")
        page.wait_for_timeout(800)

        pages = page.locator("section.page")
        count = pages.count()
        if count == 0:
            print("No <section class='page'> elements found!")
            sys.exit(1)

        for i in range(count):
            el = pages.nth(i)
            name = el.get_attribute("data-name") or f"page-{i+1:02d}"
            out_file = out_dir / f"{name}.png"
            el.screenshot(path=str(out_file))
            print(f"Rendered {out_file} ({out_file.stat().st_size // 1024} KB)")

        browser.close()

if __name__ == "__main__":
    main()
