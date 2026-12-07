password = input("Enter a password: ")
score = 0
tips = []
# Check the password length (longer passwords score higher)
if len(password) >= 8:
    score += 1
else:
    tips.append("Use at least 8 characters.")
# Check for at least one uppercase letter
if any(c.isupper() for c in password):
    score += 1
else:
    tips.append("Add an uppercase letter.")
# Check for at least one lowercase letter
if any(c.islower() for c in password):
    score += 1
else:
    tips.append("Add a lowercase letter.")
# Check for at least one number
if any(c.isdigit() for c in password):
    score += 1
else:
    tips.append("Add a number.")
# Check for at least one symbol
if any(not c.isalnum() for c in password):
    score += 1
else:
    tips.append("Add a symbol like ! or @.")
    # Check for a common password (big penalty if found)
common_passwords = ["password", "password1", "123456", "12345678", "qwerty", "abc123", "letmein", "admin"]

if password.lower() in common_passwords:
    score = 0
    tips.insert(0, "This is a very common password. Pick something else.")
if score <= 2:
    rating = "Weak"
elif score <= 4:
    rating = "Medium"
else:
    rating = "Strong"

print("Rating:", rating)
for tip in tips:
    print("-", tip)