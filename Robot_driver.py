"""
Robot Driver — Automated Web Interaction Example
Author: Evelyn Ramirez
Description:
    Demonstrates browser automation using Python and Playwright.
    The script navigates to Wikipedia, performs a search query, 
    validates the resulting page, and provides detailed console feedback.
"""

from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError


def search_wikipedia(search_term: str) -> bool:
    """
    Automates a Wikipedia search and verifies that the expected article is reached.

    Args:
        search_term (str): The term to search for on Wikipedia.

    Returns:
        bool: True if the expected article is found, otherwise False.
    """
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            print("[INFO] Opening Wikipedia homepage...")
            page.goto("https://www.wikipedia.org", timeout=20000)
            page.wait_for_selector("input[name='search']", timeout=10000)

            print(f"[INFO] Entering search term: {search_term}")
            page.fill("input[name='search']", search_term)
            page.click("button.pure-button-primary-progressive")
            page.wait_for_load_state("networkidle", timeout=20000)

            # Handle results page (if needed)
            if "search" in page.url:
                print("[INFO] Search results page detected — selecting first link...")
                page.wait_for_selector("li.mw-search-result a", timeout=10000)
                page.click("li.mw-search-result a")
                page.wait_for_load_state("networkidle", timeout=20000)

            title = page.title().strip()
            print(f"[INFO] Page title: {title}")

            if search_term.lower().split()[0] in title.lower():
                print(f"[SUCCESS] '{search_term}' page successfully located.")
                return True
            else:
                print(f"[WARNING] Page title does not match search term.")
                return False

        except PlaywrightTimeoutError:
            print("[ERROR] Timeout occurred while waiting for page or elements.")
            return False
        except Exception as e:
            print(f"[ERROR] Unexpected exception: {e}")
            return False
        finally:
            browser.close()
            print("[INFO] Browser session closed.")


def main():
    """Main function that initiates the automated test."""
    print("[START] Beginning automated browser test...")
    term = "Python (programming language)"
    success = search_wikipedia(term)
    if success:
        print("[COMPLETE] Task completed successfully.")
    else:
        print("[COMPLETE] Task completed with warnings or errors.")


if __name__ == "__main__":
    main()
