from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/cricket-match/live-scores")

    matches = page.locator("a[href*='/live-cricket-scores/']:visible")
    matches.first.wait_for()

    seen = set()
    for text in matches.all_inner_texts():
        text = " ".join(text.split())   # tidy up line breaks and spaces
        if text and text not in seen:
            seen.add(text)
            print(text)

    page.screenshot(path="score.png", full_page=True)
    browser.close()