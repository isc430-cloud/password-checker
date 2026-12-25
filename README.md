# Password Checker

A Python program that tells you how strong a password is and whether it has shown up in a known data breach.

## What it does
- Scores a password out of 5 (length, uppercase, lowercase, digits, symbols) and gives tips to improve it
- Rejects common passwords, even ones that would score 5/5, like `Password1!`
- Estimates entropy, which is how hard a password is to guess
- Checks for leaks using Have I Been Pwned, without sending your password
- Hides what you type
- Has a strong password generator in `generator.py` (not part of the main program yet)

## How to run it
You need Python 3. Download the project, open a terminal in its folder, and run:

```
python main.py
```

Type `quit` to stop.

Here is what it shows for the password `hello`:

```
Length: False
Uppercase: False
Lowercase: True
Has digits: False
Has symbols: False
Score: 1 / 5 Weak Password
Entropy: 24 bits
Password was leaked 1189327 times
Make it at least 8 characters
Use an uppercase letter
Use a digit
Use a symbol
```

To run the tests:

```
pip install pytest
python -m pytest
```

## What I learned
The breach check was my favorite part to build, and hashing was both the most fun and the hardest part. My program hashes the password and sends only the first 5 characters of the hash. The site sends back every leaked hash that starts the same way, and my program looks for a match on my computer. This is called k-anonymity. It's like giving someone one piece of a puzzle: they never get enough to see the whole thing.
