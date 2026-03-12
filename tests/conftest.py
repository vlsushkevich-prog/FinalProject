import pytest
from _pytest.fixtures import FixtureRequest
from playwright.sync_api import Page

from pages.checkboxes_page import CheckboxesPage
from utils.form_test_data import UserFactory
from pages.button_page import ButtonPage
from pages.form_page import PracticeFormPage
from pages.prompt_box_page import PromptBoxPage
from pages.password_page import PasswordFieldPage
from pages.iframe_popup_page import IframePopupPage
from pages.select_page import SelectPage
from logs.logger import get_logger


logger = get_logger()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, 'rep_' + report.when, report)
    if report.when == 'call':
        setattr(item, 'duration_call', call.duration)

@pytest.fixture(autouse=True)
def log_setup(request: FixtureRequest):
    test_name = request.node.name
    logger.info(f'~~~RUNNING {test_name}~~~')

    yield logger

    report = getattr(request.node, 'rep_call', None)
    duration = getattr(request.node, 'duration_call', 0)

    if report and report.failed:
        logger.error(f'{report.longreprtext}')
        logger.error(f'❌ TEST FAILED (Time: {duration:.2f}s)\n')
    else:
        logger.info(f'✅ TEST PASSED (Time: {duration:.2f}s)\n')

@pytest.fixture
def practice_page(page: Page):
    return PracticeFormPage(page)

@pytest.fixture
def user_factory():
    return UserFactory()

@pytest.fixture
def password_page(page: Page):
    return PasswordFieldPage(page)

@pytest.fixture
def button_page(page: Page):
    return ButtonPage(page)

@pytest.fixture
def prompt_box_page(page: Page):
    return PromptBoxPage(page)

@pytest.fixture
def iframe_popup_page(page: Page):
    return IframePopupPage(page)

@pytest.fixture
def checkboxes_page(page: Page):
    return CheckboxesPage(page)

@pytest.fixture
def select_page(page: Page):
    return SelectPage(page)
