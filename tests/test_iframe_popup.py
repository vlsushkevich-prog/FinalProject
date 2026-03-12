import pytest
from utils.password_generator import generate_password


@pytest.mark.smoke
@pytest.mark.regression
def test_submit_correct(iframe_popup_page):
    iframe_popup_page.open_iframe_popup_page()
    iframe_popup_page.launch_iframe_popup()
    correct_text = iframe_popup_page.copy_iframe_text()
    iframe_popup_page.click_check_button()
    iframe_popup_page.submit_text(correct_text)
    iframe_popup_page.verify_controls_not_displayed()
    iframe_popup_page.verify_result(option='Correct')

@pytest.mark.smoke
@pytest.mark.regression
def test_submit_incorrect(iframe_popup_page):
    iframe_popup_page.open_iframe_popup_page()
    iframe_popup_page.launch_iframe_popup()
    iframe_popup_page.click_check_button()
    iframe_popup_page.submit_text(generate_password(10))
    iframe_popup_page.verify_controls_not_displayed()
    iframe_popup_page.verify_result(option='Incorrect')

@pytest.mark.critical
def test_close_popup_by_cross(iframe_popup_page):
    iframe_popup_page.open_iframe_popup_page()
    iframe_popup_page.launch_iframe_popup()
    iframe_popup_page.close_iframe_popup(option='Cross')
    iframe_popup_page.verify_popup_not_displayed()
    iframe_popup_page.verify_controls_not_displayed()

@pytest.mark.critical
@pytest.mark.regression
def test_close_popup_by_close(iframe_popup_page):
    iframe_popup_page.open_iframe_popup_page()
    iframe_popup_page.launch_iframe_popup()
    iframe_popup_page.close_iframe_popup(option='Close')
    iframe_popup_page.verify_popup_not_displayed()
    iframe_popup_page.verify_controls_not_displayed()

@pytest.mark.extended
def test_close_popup_by_escape(iframe_popup_page):
    iframe_popup_page.open_iframe_popup_page()
    iframe_popup_page.launch_iframe_popup()
    iframe_popup_page.close_iframe_popup(option='Escape')
    iframe_popup_page.verify_popup_not_displayed()
    iframe_popup_page.verify_controls_not_displayed()

@pytest.mark.extended
def test_verify_iframe_title(iframe_popup_page):
    iframe_popup_page.open_iframe_popup_page()
    iframe_popup_page.launch_iframe_popup()
    iframe_popup_page.verify_iframe_title()
