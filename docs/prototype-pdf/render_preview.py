import asyncio
from playwright.async_api import async_playwright
from pathlib import Path

async def main():
    html_path = Path(__file__).parent / "bci-template.html"
    pdf_path = Path(__file__).parent / "bci-preview.pdf"

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(f"file://{html_path.absolute()}")
        await page.pdf(
            path=str(pdf_path),
            format="A4",
            margin={"top": "8mm", "bottom": "8mm", "left": "8mm", "right": "8mm"},
            print_background=True,
        )
        await browser.close()
    print(f"PDF gerado: {pdf_path}")

asyncio.run(main())
