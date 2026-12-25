import math

def check_length(password):
    return len(password) >= 8

def has_upper(password):
    for char in password:
        if char.isupper():
            return True
    return False

def has_lower(password):
    for char in password:
        if char.islower():
            return True
    return False

def has_digit(password):
    for char in password:
        if char.isdigit():
            return True
    return False

def has_symbol(password):
    for char in password:
        if char.isupper():
            pass
        elif char.islower():
            pass
        elif char.isdigit():
            pass
        elif char == " ":
            pass
        else:
            return True
    return False

def score_password(password):
    score = 0
    if check_length(password):
        score = score + 1
    if has_upper(password):
        score = score + 1
    if has_lower(password):
        score = score + 1
    if has_digit(password):
        score = score + 1
    if has_symbol(password):
        score = score + 1
    return score

def strength_label(score):
    if score <= 2:
        return "Weak Password"
    elif score <= 4:
        return "Medium Password"
    else:
        return "Great Password"

def password_tips(password):
    if not check_length(password):
        print("Make it at least 8 characters")
    if not has_upper(password):
        print("Use an uppercase letter")
    if not has_lower(password):
        print("Use a lowercase letter")
    if not has_digit(password):
        print("Use a digit")
    if not has_symbol(password):
        print("Use a symbol")

def is_common(password):
    with open("common_passwords.txt") as f:
        common = f.read().splitlines()
    return password in common

def estimate_entropy(password):
    pool = 0
    if has_lower(password):
        pool = 26 + pool
    if has_upper(password):
        pool = 26 + pool
    if has_digit(password):
        pool = 10 + pool
    if has_symbol(password):
        pool = 32 + pool
    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)
    return round(entropy)
