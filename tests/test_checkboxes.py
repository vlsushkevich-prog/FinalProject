import pytest
import random

@pytest.mark.smoke
@pytest.mark.regression
def test_submit_all_checkboxes(checkboxes_page) -> None:
    checkboxes_page.open_checkboxes_page()
    checkboxes_page.submit_selection(values=['One', 'Two', 'Three'])
    checkboxes_page.verify_result(values=['One', 'Two', 'Three'])

@pytest.mark.critical
def test_submit_random_checkboxes(checkboxes_page) -> None:
    random_selection = random.sample(checkboxes_page.CHECKBOXES, k=random.randint(1, 3))
    selection = [val for val in checkboxes_page.CHECKBOXES if val in random_selection]
    checkboxes_page.open_checkboxes_page()
    checkboxes_page.submit_selection(values=selection)
    checkboxes_page.verify_result(values=selection)

@pytest.mark.critical
@pytest.mark.regression
def test_submit_no_values(checkboxes_page) -> None:
    checkboxes_page.open_checkboxes_page()
    checkboxes_page.submit_selection(values=[])
    checkboxes_page.verify_result(values=[])

@pytest.mark.extended
def test_checkboxes_headers(checkboxes_page) -> None:
    checkboxes_page.open_checkboxes_page()
    checkboxes_page.verify_checkboxes_header()

@pytest.mark.extended
def test_checkboxes_deselect(checkboxes_page) -> None:
    checkboxes_page.open_checkboxes_page()
    checkboxes_page.verify_checkboxes_deselect()





