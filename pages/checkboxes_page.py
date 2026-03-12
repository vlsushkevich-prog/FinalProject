from playwright.sync_api import Page, expect
from logs.logger import get_logger


URL = 'https://www.qa-practice.com/elements/checkbox/mult_checkbox'

class CheckboxesPage:
    CHECKBOXES_HEADER = 'Checkboxes'
    CHECKBOXES = ['One', 'Two', 'Three']
    RESULT_HEADER = 'Selected checkboxes:'

    def __init__(self, page: Page) -> None:
        self.page = page
        self.logger = get_logger()
        self.header = page.locator('.form-label')
        self.submit_button = page.locator('#submit-id-submit')
        self.first_checkbox = page.get_by_label('One')
        self.second_checkbox = page.get_by_label('Two')
        self.third_checkbox = page.get_by_label('Three')
        self.result = page.locator('#result')
        self.result_value = page.locator('.result-text')

    def open_checkboxes_page(self) -> None:
        self.logger.info(f'Opening checkboxes page: {URL}')
        self.page.goto(URL)

    def submit_selection(self, values: list) -> None:
        self.logger.info(f'Submitting selection of: {values}')
        if values:
            for value in values:
                match value:
                    case 'One':
                        self.first_checkbox.click()
                    case 'Two':
                        self.second_checkbox.click()
                    case 'Three':
                        self.third_checkbox.click()
                    case _:
                        raise ValueError(f'Invalid selection: {value}')
        else:
            pass
        self.submit_button.click()

    def verify_result(self, values: list) -> None:
        self.logger.info(f'Verifying result of: {values}')
        if values:
            values_str = ', '.join(values).lower()
            expect(self.result_value).to_have_text(values_str)
            expect(self.result).to_contain_text(self.RESULT_HEADER)
        else:
            expect(self.result_value).not_to_be_visible()

    def verify_checkboxes_header(self) -> None:
        self.logger.info(f'Verifying checkboxes header')
        expect(self.header).to_have_text(self.CHECKBOXES_HEADER)

    def verify_checkboxes_deselect(self) -> None:
        self.logger.info(f'Verifying checkboxes deselect')
        self.first_checkbox.click()
        self.second_checkbox.click()
        self.third_checkbox.click()
        self.first_checkbox.click()
        self.second_checkbox.click()
        self.third_checkbox.click()
        expect(self.first_checkbox).not_to_be_checked()
        expect(self.second_checkbox).not_to_be_checked()
        expect(self.third_checkbox).not_to_be_checked()
