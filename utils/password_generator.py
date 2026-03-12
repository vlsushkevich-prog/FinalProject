import string
import random


def generate_password(length: int, use_special=True, use_lower=True, use_upper=True, use_digits=True):
    options = [
        (use_lower, string.ascii_lowercase),
        (use_upper, string.ascii_uppercase),
        (use_digits, string.digits),
        (use_special, '!@#$%^&*_+=-')
    ]
    password = []
    allowed_chars = ''

    for is_enabled, chars in options:
        if is_enabled:
            password.append(random.choice(chars))
            allowed_chars += chars

    while len(password) < length:
        password.append(random.choice(allowed_chars))

    return ''.join(password)
