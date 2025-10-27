from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException, StaleElementReferenceException
from PythonWebAPIAutomation.utilities.logger import Logger
import time
from typing import Tuple

class BasePage:
    """BasePage provides common web element interactions with retries and logging.""" 
    log = Logger().get_logger()

    def __init__(self, driver):
        """Assigns a WebDriver instance to the page object.

        Parameters:
            driver (WebDriver): Selenium WebDriver instance
        """
        self.driver = driver

    def wait_for(self, locator: Tuple, timeout: int = 15):
        """Waits for an element located by `locator` to be visible.

        Parameters:
            locator (Tuple): Selenium locator tuple e.g. (By.ID, 'elem')
            timeout (int): seconds to wait
        Returns:
            WebElement: visible element
        """
        self.log.info(f"Waiting for element: {locator}")
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    def _retry_action(self, func, retries: int = 2):
        """Retries the provided function up to `retries` times on common transient exceptions.

        Parameters:
            func (callable): function performing element interaction
            retries (int): number of retry attempts
        Returns:
            Any: return value of func if successful
        """
        last_exception = None
        for attempt in range(1, retries + 1):
            try:
                return func()
            except (StaleElementReferenceException, ElementClickInterceptedException, Exception) as e:
                last_exception = e
                self.log.warning(f"Retry {attempt} for {getattr(func, '__name__', str(func))} failed: {e}")
                time.sleep(0.5 * attempt)
        raise last_exception

    def click(self, locator: Tuple, element_name: str = 'Element'):
        """Click on an element identified by `locator`.

        Parameters:
            locator (Tuple): Selenium locator tuple
            element_name (str): friendly name for logging
        Returns:
            bool: True if click succeeded
        """
        def _do_click():
            ele = self.wait_for(locator)
            ele.click()
            return True
        self.log.info(f"Clicking on: {element_name}")
        return self._retry_action(_do_click)

    def type(self, locator: Tuple, text: str, element_name: str = 'Textbox'):
        """Type text into an element identified by `locator`.

        Parameters:
            locator (Tuple): Selenium locator tuple
            text (str): text to enter
            element_name (str): friendly name for logging
        Returns:
            bool: True if typing succeeded
        """
        def _do_type():
            ele = self.wait_for(locator)
            ele.clear()
            ele.send_keys(text)
            return True
        self.log.info(f"Typing '{text}' into: {element_name}")
        return self._retry_action(_do_type)

    def get_text(self, locator: Tuple, element_name: str = 'Element'):
        """Get visible text from an element identified by `locator`.

        Parameters:
            locator (Tuple): Selenium locator tuple
            element_name (str): friendly name for logging
        Returns:
            str: text content of the element
        """
        self.log.info(f"Getting text from {element_name}")
        ele = self.wait_for(locator)
        return ele.text
