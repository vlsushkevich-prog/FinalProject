from playwright.sync_api import Page, expect
from logs.logger import get_logger


URL = 'https://www.qa-practice.com/elements/input/passwd'

class PasswordFieldPage:
    PASSWORD_COMPLEXITY_VALIDATION_MESSAGE = 'Low password complexity'
    PASSWORD_REQUIRED_VALIDATION_MESSAGE = 'This field is required.'
    PASSWORD__INVALID_SYMBOLS_MESSAGE = 'Enter a valid string consisting of letters, numbers, underscores or hyphens.'
    RESULT_HEADER_TEXT = 'Your input was:'
    PASSWORD_FIELD_LABEL = 'Password*'

    def __init__(self, page: Page) -> None:
        self.page = page
        self.logger = get_logger()
        self.password_field = page.locator('#id_password')
        self.password_field_invalid = page.locator('#id_password.is-invalid')
        self.password_validation_message = page.locator('#error_1_id_password.invalid-feedback')
        self.result_header = page.locator('#result')
        self.result_value = page.locator('#result-text')
        self.password_label = page.locator('label[for="id_password"]')

    def open_password_field_page(self) -> None:
        self.logger.info(f'Opening password field page: {URL}')
        self.page.goto(URL)

    def submit_password(self, value: str) -> None:
        self.logger.info(f'Submitting password: {value}')
        self.password_field.fill(value)
        self.page.keyboard.press('Enter')

    def verify_password_submitted(self, value: str) -> None:
        self.logger.info(f'Verifying password is submitted')
        expect(self.password_field_invalid).not_to_be_visible()
        expect(self.password_validation_message).not_to_be_visible()
        expect(self.result_header).to_be_visible()
        expect(self.result_header).to_contain_text(self.RESULT_HEADER_TEXT)
        expect(self.result_value).to_be_visible()
        expect(self.result_value).to_have_text(value)

    def verify_password_not_submitted(self) -> None:
        self.logger.info(f'Verifying password is not submitted')
        expect(self.result_header).not_to_be_visible()
        expect(self.result_value).not_to_be_visible()
        expect(self.password_field_invalid).to_be_visible()
        expect(self.password_validation_message).to_be_visible()
        expect(self.password_validation_message).to_have_text(self.PASSWORD_COMPLEXITY_VALIDATION_MESSAGE)

    def verify_empty_password_submission(self) -> None:
        self.logger.info(f'Submitting empty password')
        expect(self.result_header).not_to_be_visible()
        expect(self.result_value).not_to_be_visible()
        expect(self.password_field_invalid).to_be_visible()
        expect(self.password_validation_message).to_be_visible()
        expect(self.password_validation_message).to_have_text(self.PASSWORD_REQUIRED_VALIDATION_MESSAGE)

    def verify_password_field_label(self) -> None:
        self.logger.info(f'Verifying password field label')
        expect(self.password_label).to_have_text(self.PASSWORD_FIELD_LABEL)
