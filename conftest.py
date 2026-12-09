import pytest
from tools import Tools


@pytest.fixture
def driver():
    browser = Tools.get_driver()
    yield browser
    Tools.quit_driver(browser)
