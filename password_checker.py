# DInterns - Password Strength Checker

print("================================")
print("     PASSWORD STRENGTH CHECKER")
print("================================")

password = input("Enter your sample password: ")

# Common password detection
common_passwords = [
    "password",
    "password123",
    "admin123",
    "welcome123",
    "qwerty123"
]

is_common = password.lower() in common_passwords

# Password analysis
length = len(password)
uppercase = any(c.isupper() for c in password)
lowercase = any(c.islower() for c in password)
numbers = any(c.isdigit() for c in password)
special = any(not c.isalnum() for c in password)

# Calculate score
score = 0

if length >= 8:
    score += 1
if uppercase:
    score += 1
if lowercase:
    score += 1
if numbers:
    score += 1
if special:
    score += 1

# Determine strength
if is_common or length < 8 or score <= 2:
    strength = "WEAK"
elif score <= 4:
    strength = "MEDIUM"
else:
    strength = "STRONG"

# Display results
print("\n========== RESULTS ==========")
print("Password Length:", length)
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Numbers:", numbers)
print("Special Characters:", special)
print("Score:", score, "/ 5")
print("Password Strength:", strength)
print("=============================")
# Password improvement tips

print("\n========== IMPROVEMENT TIPS ==========")

if length < 12:
    print("- Use at least 12 characters.")

if not uppercase:
    print("- Add uppercase letters (A-Z).")

if not lowercase:
    print("- Add lowercase letters (a-z).")

if not numbers:
    print("- Add numbers (0-9).")

if not special:
    print("- Add special characters (!, @, #, $).")

if is_common:
    print("- Avoid commonly used passwords.")

if length >= 12 and uppercase and lowercase and numbers and special and not is_common:
    print("- Good! Your sample password meets all these checks.")

print("======================================")
