from playwright.sync_api import Page, expect
from logs.logger import get_logger


URL = 'https://www.qa-practice.com/elements/alert/prompt'

class PromptBoxPage:
    CANCELLED_PROMPT_MESSAGE = 'You canceled the prompt'
    EMPTY_PROMPT_MESSAGE = 'You entered nothing'
    PROMPT_DESCRIPTION = 'Please enter some text'
    def __init__(self, page: Page) -> None:
        self.page = page
        self.logger = get_logger()
        self.prompt_box_button = page.get_by_role('link', name='Click')
        self.result_header = page.locator('#result-head')
        self.result_text = page.locator('#result-text')

    def open_prompt_box_page(self) -> None:
        self.logger.info(f'Opening Prompt Box page: {URL}')
        self.page.goto(URL)

    def submit_prompt_box(self, value: str) -> None:
        self.logger.info(f'Submitting prompt: {value}')
        self.page.on('dialog', lambda d: d.accept(value))
        self.prompt_box_button.click()

    def dismiss_prompt_box(self) -> None:
        self.logger.info('Dismissing prompt box')
        self.page.on('dialog', lambda d: d.dismiss())
        self.prompt_box_button.click()

    def verify_prompt_result(self, value: str) -> None:
        self.logger.info(f'Verifying result for the value: {value}')
        expect(self.result_text).to_have_text(value)

    def verify_cancelled_prompt_result(self) -> None:
        self.logger.info('Verifying cancelled prompt message')
        expect(self.result_text).to_have_text(self.CANCELLED_PROMPT_MESSAGE)

    def verify_empty_prompt_result(self) -> None:
        self.logger.info('Verifying empty prompt message')
        expect(self.result_text).to_have_text(self.EMPTY_PROMPT_MESSAGE)

    def verify_prompt_content(self) -> None:
        self.logger.info('Verifying prompt content')
        dialog_error = None

        def handle_dialog(dialog):
            nonlocal dialog_error
            try:
                assert dialog.message == self.PROMPT_DESCRIPTION
                assert dialog.type == 'prompt'
            except AssertionError as e:
                dialog_error = e
            finally:
                dialog.dismiss()

        self.page.on('dialog', handle_dialog)
        self.prompt_box_button.click()
        if dialog_error:
            raise dialog_error


