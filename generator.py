import secrets
import string
from checks import score_password

def generate_password(length):
    password = ""
    allowed_char = string.ascii_letters + string.digits + string.punctuation
    for i in range(length):
        char = secrets.choice(allowed_char)
        password = password + char
    return password

def generate_strong_password(length):
    while True:
        password = generate_password(length)
        if score_password(password) == 5:
            return password
