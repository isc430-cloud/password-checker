import math 

def check_length(password):
   return len(password) >= 8 

#print(check_length("abc"))
#print(check_length("abcdefgh"))
#print(check_length(""))

def has_upper(password):

    for char in password: 
         if char.isupper(): 
             return True 
    return False 
#print(has_upper("hello"))
#print(has_upper("Hello"))
#print(has_upper(""))

def has_lower(password):

    for char in password: 
         if char.islower(): 
            return True 
    return False 
#print(has_lower("hello"))
#print(has_lower("HELLO"))
#print(has_lower(""))

def has_digit(password):

    for char in password: 
         if char.isdigit(): 
             return True 
    return False 
#print(has_digit("hel3o"))
#print(has_digit("Hello"))
#print(has_digit(""))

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

#print(has_symbol("Mega23star@"))
#print(has_symbol("Mega23star"))
#print(has_symbol(""))
#print(has_symbol("hi there"))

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
#print(score_password("abc"))
#print(score_password("Mega23star@"))
#print(score_password("PASSWORD1"))

def strength_label(score): 
    if score <= 2: 
        return "Weak Password"
    elif score <= 4:
        return "Medium Password"
    else: 
        return "Great Password" 
#print(strength_label(1))
#print(strength_label(3))
#print(strength_label(5))

def password_tips(password): 
    if not check_length(password):
        print("Make it at least 8 characters")
    if not has_upper(password):
        print("Use an uppercase letter")
    if not has_lower(password):
        print("Use an Lowercase letter.")
    if not has_digit(password):
        print("Use a Digit")
    if not has_symbol(password):
        print("Use a symbol.")
    

def is_common(password): 
    with open("common_passwords.txt") as f:
        common = f.read().splitlines()
    return password in common
#print(is_common("qwerty"))
#print(is_common("Mega23star@"))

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
#print(estimate_entropy("Password1!"))
#print(estimate_entropy("purpletigerrunsfast"))
#print(estimate_entropy("   "))