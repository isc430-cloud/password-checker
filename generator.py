import secrets
import string
from checks import check_length, has_upper, has_digit, has_lower, has_symbol, score_password, strength_label, password_tips,is_common

def generate_password(length): 
    password = ""
    allowed_char = string.ascii_letters + string.digits + string.punctuation
    for i in range(length): 
       char = secrets.choice(allowed_char)
       password = password + char 
    return password 

#print(generate_password(12))
#print(generate_password(12))

def generate_strong_password(length): 
    while True:
        password = generate_password(length)
        if  score_password(password)== 5:
         return password

#print(generate_strong_password(12))