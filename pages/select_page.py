from playwright.sync_api import Page, expect
from logs.logger import get_logger


URL = 'https://www.qa-practice.com/elements/select/single_select'

class SelectPage:
    SELECTOR_HEADER = 'Choose language*'
    SELECTOR_VALUES = [
        'Python',
        'Ruby',
        'JavaScript',
        'Java',
        'C#'
    ]
    RESULT_HEADER = 'You selected'

    def __init__(self, page: Page) -> None:
        self.page = page
        self.logger = get_logger()
        self.selector = page.locator('#id_choose_language')
        self.selector_label = page.locator('label[for="id_choose_language"]')
        self.result = page.locator('#result')
        self.result_value = page.locator('#result-text')
        self.submit_button = page.locator('#submit-id-submit')

    def open_select_page(self) -> None:
        self.logger.info(f'Opening checkboxes page: {URL}')
        self.page.goto(URL)

    def submit_value(self, value: str) -> None:
        self.logger.info(f'Submitting value: {value}')
        if value:
            self.selector.select_option(value=value)
        else:
            pass
        self.submit_button.click()

    def verify_result(self, value: str) -> None:
        self.logger.info(f'Verifying result for the value: {value}')
        if value:
            expect(self.result).to_contain_text(self.RESULT_HEADER)
            expect(self.result_value).to_have_text(value)
        else:
            expect(self.result).not_to_be_visible()

    def verify_selector_header(self) -> None:
        self.logger.info('Verifying selector header')
        expect(self.selector_label).to_have_text(self.SELECTOR_HEADER)

