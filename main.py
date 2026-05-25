import re
import bcrypt
import random
import string

# Load common passwords
with open("common_passwords.txt", "r", encoding="utf-8") as file:
    common_passwords = set(file.read().splitlines())

def check_password_strength(password):
    score = 0

    length = len(password)

    has_upper = bool(re.search(r"[A-Z]", password))
    has_lower = bool(re.search(r"[a-z]", password))
    has_digit = bool(re.search(r"\d", password))
    has_special = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))

    if length >= 8:
        score += 1
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_special:
        score += 1

    print("\nPASSWORD ANALYSIS")
    print("-------------------")
    print(f"Length: {length}")
    print(f"Uppercase: {has_upper}")
    print(f"Lowercase: {has_lower}")
    print(f"Numbers: {has_digit}")
    print(f"Special Characters: {has_special}")

    # Common password check
    if password in common_passwords:
        print("\nWARNING: Password found in common passwords list!")
        score -= 2

    # Strength result
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    print(f"\nPassword Strength: {strength}")

    # Crack time estimate
    guesses_per_second = 1_000_000_000
    combinations = (94 ** length)
    seconds = combinations / guesses_per_second

    print(f"Estimated brute-force crack time: {seconds:.2e} seconds")

    # Suggest stronger password
    suggested = generate_strong_password()
    print(f"\nSuggested Strong Password: {suggested}")

    # Hash password using bcrypt
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    print("\nBcrypt Hashed Password:")
    print(hashed.decode())

def generate_strong_password(length=14):
    chars = string.ascii_letters + string.digits + "!@#$%^&*()"
    return ''.join(random.choice(chars) for _ in range(length))

# Main
password = input("Enter password to audit: ")

check_password_strength(password)