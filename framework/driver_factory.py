from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.remote.webdriver import WebDriver
from typing import Optional, Dict

class DriverFactory:
    """Factory to create or attach to WebDriver instances.

    Supports:
    - start_browser(): start a normal browser session
    - attach_to_existing_browser(): attach to chrome with remote debugging
    - remote grid sessions via remote param
    """

    def __init__(self, browser: str = 'chrome', headless: bool = False, remote: Optional[Dict] = None, reuse_profile: Optional[str] = None):
        """Initialize DriverFactory.

        Parameters:
            browser (str): 'chrome' or 'edge'
            headless (bool): whether to start in headless mode
            remote (dict|None): remote settings e.g. {'url': 'http://grid:4444/wd/hub', 'capabilities': {...}}
            reuse_profile (str|None): path to chrome user-data-dir to reuse session (MFA workaround)
        """
        self.browser = browser.lower()
        self.headless = headless
        self.remote = remote
        self.reuse_profile = reuse_profile

    def start_browser(self) -> WebDriver:
        """Start a local browser instance based on configuration.

        Returns:
            WebDriver: started webdriver instance
        """
        if self.remote:
            from selenium.webdriver import Remote
            driver = Remote(command_executor=self.remote.get('url'), desired_capabilities=self.remote.get('capabilities', {}))
            driver.maximize_window()
            driver.implicitly_wait(5)
            return driver

        if self.browser == 'chrome':
            options = ChromeOptions()
            if self.headless:
                options.add_argument('--headless=new')
                options.add_argument('--disable-gpu')
            if self.reuse_profile:
                options.add_argument(f'--user-data-dir={self.reuse_profile}')
            service = ChromeService()
            driver = webdriver.Chrome(service=service, options=options)
        elif self.browser == 'edge':
            options = EdgeOptions()
            if self.headless:
                options.add_argument('--headless=new')
                options.add_argument('--disable-gpu')
            service = EdgeService()
            driver = webdriver.Edge(service=service, options=options)
        else:
            raise ValueError(f"Unsupported browser: {self.browser}")

        driver.maximize_window()
        driver.implicitly_wait(5)
        return driver

    def attach_to_existing_browser(self, debugger_address: str = '127.0.0.1:9222') -> WebDriver:
        """Attach to an already running Chrome instance in remote debug mode.

        Parameters:
            debugger_address (str): host:port where Chrome was launched with --remote-debugging-port
        Returns:
            WebDriver: attached webdriver instance
        """
        options = ChromeOptions()
        options.debugger_address = debugger_address
        if self.reuse_profile:
            options.add_argument(f'--user-data-dir={self.reuse_profile}')
        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(5)
        return driver

    # Backwards-compatible alias
    def get_driver(self) -> WebDriver:
        """Alias to start_browser() to keep older call sites working."""
        return self.start_browser()
