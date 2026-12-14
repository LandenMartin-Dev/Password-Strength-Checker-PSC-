import hashlib
import string
import urllib.request

def get_tips(password):
    tips = []
    if len(password) < 12:
        tips.append("Make it at least 12 characters long.")
    if not any(c.islower() for c in password):
        tips.append("Add lowercase letters.")
    if not any(c.isupper() for c in password):
        tips.append("Add uppercase letters.")
    if not any(c.isdigit() for c in password):
        tips.append("Add numbers.")
    if not any(c in string.punctuation for c in password):
        tips.append("Add symbols like ! @ # $.")
    return tips

def check_password(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    return "Strong"

def times_leaked(password):
    sha1 = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
    url = "https://api.pwnedpasswords.com/range/" + prefix
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "password-checker"})
        with urllib.request.urlopen(request, timeout=10) as response:
            data = response.read().decode("utf-8")
    except Exception:
        return None
    for line in data.splitlines():
        hash_suffix, count = line.split(":")
        if hash_suffix == suffix:
            return int(count)
    return 0

password = input("Enter a password: ")
strength = check_password(password)
print("Strength:", strength)

if strength == "Weak":
    print("This password is weak. To make it strong:")
    for tip in get_tips(password):
        print("-", tip)
elif strength == "Medium":
    print("Decent, but not strong yet. To improve it:")
    for tip in get_tips(password):
        print("-", tip)
else:
    print("Great job! This is a strong password. Use it only for one account.")

leaks = times_leaked(password)
if leaks is None:
    print("Could not check the leaked password database. Check your internet.")
elif leaks > 0:
    print("WARNING: This password appeared in", leaks, "known data leaks. Do not use it!")
else:
    print("Good news: this password was not found in known data leaks.")
