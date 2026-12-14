from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from core.entities.browser import Browser

    browser: Browser


class _BrowserProxy:
    def __init__(self):
        self._browser: Optional["Browser"] = None

    def init(self, browser_: Browser):
        self._browser = browser_

    def __getattr__(self, name: str):
        if self._browser is None:
            raise RuntimeError(
                "Browser not initialized. Use fixture 'browser_management' first."
            )

        return getattr(self._browser, name)


browser = _BrowserProxy()  # noqa

"""
# 1. Python looks for 'open' on browser (_BrowserProxy instance)
# 2. Not found as direct attribute
# 3. Calls __getattr__(browser, 'open')
# 4. __getattr__ finds self._browser is initialized (it's the real Browser)
# 5. Returns getattr(real_browser, 'open') → Browser.open method
# 6. Python calls the method with "https://example.com"
# 7. The real Browser handles the request

"""
