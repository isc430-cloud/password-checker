from getpass import getpass
from checks import check_length, has_upper, has_digit, has_lower, has_symbol, score_password, strength_label, password_tips, is_common, estimate_entropy
from breach import check_breach

def main():
    while True:
        password = getpass("Enter Password: ")
        if password == "quit":
            break
        if password == "":
            print("You typed nothing, try again.")
            continue
        if is_common(password):
            print("Password is common, please try again.")
            continue

        print("Length:", check_length(password))
        print("Uppercase:", has_upper(password))
        print("Lowercase:", has_lower(password))
        print("Has digits:", has_digit(password))
        print("Has symbols:", has_symbol(password))
        score = score_password(password)
        print("Score:", score, "/ 5", strength_label(score))
        print("Entropy:", estimate_entropy(password), "bits")

        leaks = check_breach(password)
        if leaks is None:
            print("Could not check for leaks. Check your internet and try again.")
        elif leaks == 0:
            print("Password was not found in any leaks")
        else:
            print("Password was leaked", leaks, "times")

        password_tips(password)

main()
