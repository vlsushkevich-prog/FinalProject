import pytest
import random


@pytest.mark.smoke
@pytest.mark.regression
def test_select_random_values(select_page) -> None:
    value = random.choice(select_page.SELECTOR_VALUES)
    select_page.open_select_page()
    select_page.submit_value(value)
    select_page.verify_result(value)

@pytest.mark.smoke
@pytest.mark.regression
def test_empty_selection(select_page) -> None:
    select_page.open_select_page()
    select_page.submit_value('')
    select_page.verify_result('')

@pytest.mark.extended
def test_selector_headers(select_page) -> None:
    select_page.open_select_page()
    select_page.verify_selector_header()