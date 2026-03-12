import pytest

@pytest.mark.extended
def test_button_disabled_by_default(button_page, value='Disabled'):
    button_page.open_button_page()
    button_page.verify_button_state(value)

@pytest.mark.smoke
@pytest.mark.regression
def test_enabled_button_click(button_page, value='Enabled'):
    button_page.open_button_page()
    button_page.change_state(value)
    button_page.verify_button_state(value)
    button_page.click_submit_button()
    button_page.verify_submit_result()

@pytest.mark.smoke
def test_disabled_button_click(button_page, value='Disabled'):
    button_page.open_button_page()
    button_page.change_state(value)
    button_page.verify_button_state(value)
    button_page.click_submit_button()
    button_page.verify_submit_no_result()

@pytest.mark.extended
def test_several_state_changes(button_page):
    button_page.open_button_page()
    button_page.change_state('Enabled')
    button_page.change_state('Disabled')
    button_page.change_state('Enabled')
    button_page.verify_button_state('Enabled')

@pytest.mark.extended
def test_selector_header(button_page):
    button_page.open_button_page()
    button_page.verify_selector_header()

