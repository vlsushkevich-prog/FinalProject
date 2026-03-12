import pytest
from utils.password_generator import generate_password

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize('value', [
    generate_password(1),
    generate_password(100)
])
def test_prompt_submit(prompt_box_page, value: str) -> None:
    prompt_box_page.open_prompt_box_page()
    prompt_box_page.submit_prompt_box(value)
    prompt_box_page.verify_prompt_result(value)

@pytest.mark.critical
@pytest.mark.regression
def test_cancelled_prompt(prompt_box_page) -> None:
    prompt_box_page.open_prompt_box_page()
    prompt_box_page.dismiss_prompt_box()
    prompt_box_page.verify_cancelled_prompt_result()

@pytest.mark.extended
def test_empty_prompt_submit(prompt_box_page, value='') -> None:
    prompt_box_page.open_prompt_box_page()
    prompt_box_page.submit_prompt_box(value)
    prompt_box_page.verify_empty_prompt_result()

@pytest.mark.extended
def test_prompt_content(prompt_box_page) -> None:
    prompt_box_page.open_prompt_box_page()
    prompt_box_page.verify_prompt_content()