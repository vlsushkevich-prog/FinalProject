from utils.password_generator import generate_password
import pytest


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize('password', [
    generate_password(8),
    generate_password(1000)
])
def test_valid_password(password_page, password) -> None:
    password_page.open_password_field_page()
    password_page.submit_password(password)
    password_page.verify_password_submitted(password)

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize('password', [' ', '        '])
def test_password_is_required(password_page, password) -> None:
    password_page.open_password_field_page()
    password_page.submit_password(password)
    password_page.verify_empty_password_submission()

@pytest.mark.critical
@pytest.mark.regression
@pytest.mark.parametrize('password', [
    generate_password(4),
    generate_password(7)
])
def test_password_min_length(password_page, password) -> None:
    password_page.open_password_field_page()
    password_page.submit_password(password)
    password_page.verify_password_not_submitted()

@pytest.mark.critical
def test_password_no_digits(password_page) -> None:
    password_page.open_password_field_page()
    password_page.submit_password(generate_password(8, use_digits=False))
    password_page.verify_password_not_submitted()

@pytest.mark.critical
def test_password_no_lowercase(password_page) -> None:
    password_page.open_password_field_page()
    password_page.submit_password(generate_password(8, use_lower=False))
    password_page.verify_password_not_submitted()

@pytest.mark.critical
def test_password_no_uppercase(password_page) -> None:
    password_page.open_password_field_page()
    password_page.submit_password(generate_password(8, use_upper=False))
    password_page.verify_password_not_submitted()

@pytest.mark.critical
def test_password_no_special_symbols(password_page) -> None:
    password_page.open_password_field_page()
    password_page.submit_password(generate_password(8, use_special=False))
    password_page.verify_password_not_submitted()

@pytest.mark.extended
def test_password_one_of_each_type(password_page) -> None:
    password = generate_password(4) + 'ыыыы'
    password_page.open_password_field_page()
    password_page.submit_password(password)
    password_page.verify_password_submitted(password)

@pytest.mark.extended
def test_password_field_label(password_page) -> None:
    password_page.open_password_field_page()
    password_page.verify_password_field_label()