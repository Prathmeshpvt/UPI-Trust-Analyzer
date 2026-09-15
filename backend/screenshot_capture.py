from playwright.sync_api import sync_playwright
import os


def capture_screenshot(url):

    try:

        screenshot_folder = os.path.join("backend", "screenshots")
        os.makedirs(screenshot_folder, exist_ok=True)

        image_path = os.path.join(screenshot_folder, "website.png")

        with sync_playwright() as p:

            browser = p.chromium.launch(headless=True)

            page = browser.new_page(
                viewport={"width": 1366, "height": 768}
            )

            # Faster loading
            page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=30000
            )

            # Give JS some time
            page.wait_for_timeout(5000)

            page.screenshot(
                path=image_path,
                full_page=True
            )

            browser.close()

        if os.path.exists(image_path):
            return image_path

        return None

    except Exception as e:

        print("Screenshot Error:", e)
        return None