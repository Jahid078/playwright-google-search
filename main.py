from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=True, args=['--no-sandbox', '--disable-setuid-sandbox'])
        page = browser.new_page()

        try:
            # Go to Google
            print("Navigating to Google...")
            page.goto("https://www.google.com")

            # Handle cookie consent if visible
            try:
                if page.is_visible("button:has-text('Accept all')"):
                    print("Accepting cookies...")
                    page.click("button:has-text('Accept all')")
            except:
                pass
            
            # Verify title
            print(f"Page title: {page.title()}")
            
            # Search
            query = "what is the future of SDET role in IT"
            print(f"Searching for: {query}")
            
            # Wait for selector with timeout
            page.wait_for_selector("textarea[name='q'], input[name='q']", timeout=10000)
            page.fill("textarea[name='q'], input[name='q']", query)
            
            # Press enter
            page.keyboard.press("Enter")
            
            # Wait for results
            # The search results container usually has id 'search' or similar
            # We wait a bit or wait for selector
            # page.wait_for_selector("h3", timeout=10000)
            page.wait_for_timeout(5000)
            
            # Take screenshot
            page.screenshot(path="d:/playwright-google-search/result.png")
            print("Screenshot saved to result.png")
            
        except Exception as e:
            print(f"Error occurred: {e}")
            with open("d:/playwright-google-search/error.log", "w") as f:
                f.write(str(e))
            try:
                page.screenshot(path="d:/playwright-google-search/debug_error.png")
                print("Debug screenshot saved to debug_error.png")
            except:
                pass

        finally:
            browser.close()

if __name__ == "__main__":
    run()
