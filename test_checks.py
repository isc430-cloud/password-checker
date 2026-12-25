from checks import check_length, score_password, is_common
from breach import hash_password

def test_short_password():
    assert check_length("abc") == False

def test_strong_score():
    assert score_password("Mega23star@") == 5

def test_weak_score():
    assert score_password("abc") == 1

def test_common_password():
    assert is_common("qwerty") == True

def test_hash():
    assert hash_password("password")[:5] == "5BAA6"
