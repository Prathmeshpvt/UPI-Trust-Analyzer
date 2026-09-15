from playwright.sync_api import sync_playwright


def check_login_form(url):
    try:
        with sync_playwright() as p:

            browser = p.chromium.launch(
                headless=True,
                args=[
                    "--disable-blink-features=AutomationControlled"
                ]
            )

            context = browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
                viewport={"width": 1366, "height": 768},
                locale="en-IN"
            )

            page = context.new_page()

            page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=60000
            )

            page.wait_for_timeout(3000)

            html = page.content().lower()

            login_keywords = [
                "login",
                "log in",
                "signin",
                "sign in",
                "account",
                "email",
                "username",
                "password",
                "otp"
            ]

            keyword_found = any(
                k in html
                for k in login_keywords
            )

            password_found = (
                page.locator("input[type='password']").count() > 0
            )

            login_elements = (
                page.locator("text=Sign in").count()
                + page.locator("text=Login").count()
                + page.locator("text=Log in").count()
                + page.locator("text=Account").count()
                + page.locator("text=Hello, sign in").count()
            )

            login_form = (
                keyword_found
                or login_elements > 0
                or password_found
            )

            browser.close()

            return {
                "login_form": login_form,
                "password_field": password_found
            }

    except Exception as e:
        print("Playwright Error:", e)

        return {
            "login_form": False,
            "password_field": False
        }