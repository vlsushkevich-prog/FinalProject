from playwright.sync_api import Page, expect
from logs.logger import get_logger


URL = 'https://www.qa-practice.com/elements/button/disabled'

class ButtonPage:
    SELECTOR_HEADER = 'Select state'

    def __init__(self, page: Page) -> None:
        self.page = page
        self.logger = get_logger()
        self.state_dropdown = page.locator('//select[@name="select_state"]')
        self.submit_button = page.locator('#submit-id-submit')
        self.result = page.locator('.result-text')
        self.selector_label = page.locator('label[for="id_select_state"]')

    def open_button_page(self) -> None:
        self.logger.info(f'Opening button page: {URL}')
        self.page.goto(URL)

    def change_state(self, value: str) -> None:
        self.logger.info(f'Change state to {value}')
        self.state_dropdown.select_option(value)

    def verify_button_state(self, value: str) -> None:
        self.logger.info(f'Verify button state: {value}')
        if value == 'Enabled':
            expect(self.submit_button).to_be_enabled()
        elif value == 'Disabled':
            expect(self.submit_button).to_be_disabled()

    def click_submit_button(self) -> None:
        self.logger.info('Clicking submit button')
        self.submit_button.click(force=True)

    def verify_submit_result(self) -> None:
        self.logger.info('Verifying submit result')
        expect(self.result).to_be_visible()
        expect(self.result).to_have_text('Submitted')

    def verify_submit_no_result(self) -> None:
        self.logger.info('Verifying not submitted')
        expect(self.result).not_to_be_visible()

    def verify_selector_header(self) -> None:
        self.logger.info('Verifying selector header')
        expect(self.selector_label).to_have_text(self.SELECTOR_HEADER)
