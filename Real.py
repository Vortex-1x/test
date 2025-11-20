from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # متصفح مرئي
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                       "(KHTML, مثل Gecko) Chrome/123.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 800}
        )
        page = context.new_page()
        page.goto("https://amiunique.org/")
        print("Page title:", page.title())

        # مثال للحصول على HTML
        html = page.content()
        print(html)

        browser.close()

if __name__ == "__main__":
    main()
