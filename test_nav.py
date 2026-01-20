from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        # Check if we can launch with args that helps stability
        browser = p.chromium.launch(headless=True, args=['--no-sandbox', '--disable-setuid-sandbox'])
        page = browser.new_page()
        try:
            print("Navigating to example.com...")
            page.goto("http://example.com")
            print(f"Title: {page.title()}")
            
            print("Navigating to google.com...")
            page.goto("https://www.google.com")
            print(f"Google Title: {page.title()}")
        except Exception as e:
            print(f"Error: {e}")
        browser.close()

if __name__ == "__main__":
    run()
