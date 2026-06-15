import re
import math
import random
import string

COMMON_PASSWORDS = {
    "password",
    "123456",
    "qwerty",
    "admin",
    "letmein"
}

def calculate_entropy(password):
    charset = 0

    if re.search(r'[a-z]', password):
        charset += 26
    if re.search(r'[A-Z]', password):
        charset += 26
    if re.search(r'[0-9]', password):
        charset += 10
    if re.search(r'[^A-Za-z0-9]', password):
        charset += 32

    if charset == 0:
        return 0

    return round(len(password) * math.log2(charset), 2)

def analyze_password(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    if re.search(r'[a-z]', password):
        score += 1
    if re.search(r'[A-Z]', password):
        score += 1
    if re.search(r'[0-9]', password):
        score += 1
    if re.search(r'[^A-Za-z0-9]', password):
        score += 1

    entropy = calculate_entropy(password)

    if password.lower() in COMMON_PASSWORDS:
        return "Weak", entropy

    if score <= 3:
        return "Weak", entropy
    elif score <= 5:
        return "Medium", entropy
    else:
        return "Strong", entropy

def generate_strong_password(length=16):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(chars) for _ in range(length))

password = input("Enter Password: ")

strength, entropy = analyze_password(password)

print("\nPassword Analysis")
print("------------------")
print("Strength:", strength)
print("Entropy:", entropy, "bits")

if strength != "Strong":
    print("\nSuggested Strong Password:")
    print(generate_strong_password())
