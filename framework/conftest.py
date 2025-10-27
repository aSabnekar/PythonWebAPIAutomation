import pytest
from PythonWebAPIAutomation.framework.driver_factory import DriverFactory
from PythonWebAPIAutomation.utilities.reporting import Reporter
from PythonWebAPIAutomation.utilities.config_reader import ConfigReader

def pytest_addoption(parser):
    parser.addoption('--browser', action='store', default='chrome', help='Browser: chrome or edge')
    parser.addoption('--headless', action='store_true', help='Run tests headless')
    parser.addoption('--report', action='store', default='html', help='report: html | allure | all')
    parser.addoption('--remote', action='store', default=None, help='Remote selenium executor URL (Selenium Grid)')
    parser.addoption('--attach-debug', action='store_true', help='Attach to an existing chrome debug instance')
    parser.addoption('--debug-port', action='store', default='9222', help='Debugging port for attaching to Chrome')

def _get_home_url():
    cfg = ConfigReader('config.ini')
    env = cfg.get('settings', 'default_env')
    return cfg.get(env, 'base_url')

@pytest.fixture(scope='function')
def driver(request):
    browser = request.config.getoption('--browser')
    headless = request.config.getoption('--headless')
    remote_url = request.config.getoption('--remote') or None
    attach_debug = request.config.getoption('--attach-debug')
    debug_port = request.config.getoption('--debug-port')

    remote_settings = {'url': remote_url, 'capabilities': {}} if remote_url else None
    cfg = ConfigReader('config.ini')
    reuse_profile = cfg.get('settings', 'reuse_profile') if cfg.has_option('settings', 'reuse_profile') else None

    df = DriverFactory(browser=browser, headless=headless, remote=remote_settings, reuse_profile=reuse_profile)

    if attach_debug:
        drv = df.attach_to_existing_browser(f'127.0.0.1:{debug_port}')
    else:
        drv = df.start_browser()

    home = _get_home_url()
    if home:
        try:
            drv.get(home)
        except Exception:
            pass

    request.node._driver = drv
    yield drv

    try:
        drv.quit()
    except:
        pass

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == 'call' and rep.failed:
        driver = getattr(item, '_driver', None)
        Reporter.capture_screenshot(driver, item.nodeid)
