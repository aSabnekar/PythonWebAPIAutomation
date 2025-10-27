from pathlib import Path
from datetime import datetime

class Reporter:
    """Handles screenshot naming and capture to screenshots/ directory.""" 
    SCREENSHOT_DIR = Path('screenshots')
    SCREENSHOT_DIR.mkdir(exist_ok=True)

    @staticmethod
    def timestamp():
        """Return timestamp string used in filenames.""" 
        return datetime.now().strftime('%Y%m%d_%H%M%S')

    @staticmethod
    def screenshot_name(testcase_method: str):
        """Format screenshot name as TestCase_MethodName_Timestamp.png.

        Parameters:
            testcase_method (str): pytest nodeid like 'tests/test_x.py::TestClass::test_method'
        Returns:
            str: filename for the screenshot
        """
        ts = Reporter.timestamp()
        sanitized = testcase_method.replace('::', '_').replace('/', '_')
        return f"{sanitized}_{ts}.png"

    @staticmethod
    def capture_screenshot(driver, testcase_method: str):
        """Capture screenshot and save to screenshots/ directory.

        Parameters:
            driver (WebDriver): selenium driver instance
            testcase_method (str): pytest nodeid for naming
        Returns:
            str|None: path to saved screenshot or None on failure
        """
        if not driver:
            return None
        name = Reporter.screenshot_name(testcase_method)
        path = Reporter.SCREENSHOT_DIR / name
        try:
            driver.save_screenshot(str(path))
            return str(path)
        except Exception:
            return None
