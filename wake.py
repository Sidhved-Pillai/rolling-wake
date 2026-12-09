"""Wake Rolling's public login page without signing in or reading workspace data."""
import time

from playwright.sync_api import sync_playwright

URL = 'https://project-rolling.streamlit.app/'


def wake(page, timeout=300):
    page.goto(URL, wait_until='domcontentloaded', timeout=60000)
    deadline = time.monotonic() + timeout
    clicked = False
    while time.monotonic() < deadline:
        for frame in page.frames:
            # Successful readiness requires Rolling's actual login form, not HTTP 200.
            if frame.get_by_placeholder('Enter access code', exact=True).is_visible():
                print('Rolling login page is ready. No sign-in performed.')
                return
            button = frame.get_by_role('button', name='Yes, get this app back up!', exact=True)
            if button.is_visible() and button.is_enabled():
                button.click(timeout=10000)
                clicked = True
                print('Requested Streamlit wake-up.')
        page.wait_for_timeout(3000)
    raise RuntimeError('Rolling login did not become ready; wake requested: ' + str(clicked))


if __name__ == '__main__':
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            wake(browser.new_page())
        finally:
            browser.close()
