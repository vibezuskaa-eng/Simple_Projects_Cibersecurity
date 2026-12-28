def verify_password(key):
    points = 0
    variations = [
    any(1 for c in key if c.isupper()),
    any(1 for c in key if c.islower()),
    any(1 for c in key if c.isdigit()),
    any(1 for c in key if not c.isalnum() and not c.isspace()),
    1 if 8 < len(key) < 12 else 0,
    2 if 12 <= len(key) < 16 else 0,
    3 if len(key) >= 16 else 0
    ]
    points += sum(variations)
    if points < 3:
        return "Password too weak"
    elif points < 5:
        return "Weak password"
    elif points < 7:
        return "Reasonable password"
    else:
        return "Strong password"
n1 = str(input("write your password:     "))
print(verify_password(n1))