from playwright.sync_api import Page, expect
from logs.logger import get_logger


URL = 'https://www.qa-practice.com/elements/popup/iframe_popup'

class IframePopupPage:
    IFRAME_TITLE = 'Iframe page title'
    CORRECT_RESULT_TEXT = 'Correct!'
    INCORRECT_RESULT_TEXT = 'Nope. Better luck next time!'

    def __init__(self, page: Page) -> None:
        self.logger = get_logger()
        self.page = page
        self.launch_button = page.get_by_role('button', name='Launch Pop-Up')
        self.modal_window = page.locator('.modal-content')
        self.cross_button = self.modal_window.locator('.btn-close')
        self.close_button = self.modal_window.locator('.btn.btn-secondary')
        self.check_button = self.modal_window.get_by_role('button', name='Check')
        self.iframe = page.frame_locator('iframe.embed-responsive-item')
        self.iframe_title = self.iframe.locator('h1')
        self.iframe_text = self.iframe.locator('#text-to-copy')
        self.text_input = page.locator('#id_text_from_iframe')
        self.submit_button = page.get_by_role('button', name='Submit')
        self.result = page.locator('#check-result')

    def open_iframe_popup_page(self) -> None:
        self.logger.info(f'Opening iframe popup page: {URL}')
        self.page.goto(URL)

    def launch_iframe_popup(self) -> None:
        self.logger.info('Launching iframe popup')
        self.launch_button.click()

    def close_iframe_popup(self, option: str) -> None:
        self.logger.info(f'Closing iframe popup with: {option}')
        if option == 'Cross':
            self.cross_button.click()
        elif option == 'Close':
            self.close_button.click()
        else:
            self.page.keyboard.press('Escape')

    def click_check_button(self) -> None:
        self.logger.info('Clicking check button')
        self.check_button.click()

    def copy_iframe_text(self) -> str:
        iframe_text = self.iframe_text.inner_text()
        self.logger.info(f'Copying iframe text: {iframe_text}')
        return iframe_text

    def submit_text(self, value: str) -> None:
        self.logger.info(f'Submitting text: {value}')
        self.text_input.fill(value)
        self.submit_button.click()

    def verify_result(self, option: str) -> None:
        self.logger.info(f'Verifying {option} result')
        if option == 'Correct':
            expect(self.result).to_have_text(self.CORRECT_RESULT_TEXT)
            expect(self.result).to_have_css('background-color', 'rgb(209, 231, 221)')
        elif option == 'Incorrect':
            expect(self.result).to_have_text(self.INCORRECT_RESULT_TEXT)
            expect(self.result).to_have_css('background-color', 'rgb(255, 243, 205)')

    def verify_controls_not_displayed(self) -> None:
        self.logger.info('Verifying controls are not displayed')
        expect(self.text_input).not_to_be_visible()
        expect(self.submit_button).not_to_be_visible()

    def verify_popup_not_displayed(self) -> None:
        self.logger.info('Verifying iframe is not displayed')
        expect(self.modal_window).not_to_be_visible()

    def verify_iframe_title(self) -> None:
        self.logger.info('Verifying iframe title')
        expect(self.iframe_title).to_have_text(self.IFRAME_TITLE)

