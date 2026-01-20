from playwright.sync_api import sync_playwright

def run():
    print("Starting Playwright...")
    with sync_playwright() as p:
        print("Launching browser...")
        try:
            browser = p.chromium.launch(headless=True)
            print("Browser launched successfully.")
            page = browser.new_page()
            print("Page created successfully.")
            browser.close()
            print("Browser closed.")
        except Exception as e:
            print(f"Error during launch/page: {e}")

if __name__ == "__main__":
    run()
