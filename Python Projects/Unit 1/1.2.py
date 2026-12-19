import re
import string

paragraph = input("Enter a paragraph: ")

words = paragraph.split()
sentences = re.split(r'[.!?]+', paragraph)
sentences = [s for s in sentences if s.strip()]

print("\n--- TEXT ANALYSIS ---")

print("Word Count:", len(words))
print("Sentence Count:", len(sentences))

uppercase = sum(ch.isupper() for ch in paragraph)
lowercase = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

palindromes = [
    word for word in words
    if len(word) > 1 and word.lower() == word[::-1].lower()
]

print("Palindrome Words:", palindromes)

reversed_words = [word[::-1] for word in words]
print("Reversed Words:", reversed_words)

print("\n--- MASKED PREVIEW ---")

masked = re.sub(
    r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
    '********@********',
    paragraph
)

print(masked)

password = input("\nEnter your password: ")

rules = [
    len(password) >= 10,
    any(ch.isupper() for ch in password) and any(ch.islower() for ch in password),
    any(ch.isdigit() for ch in password),
    any(ch in string.punctuation for ch in password),
    not any(ch.isspace() for ch in password)
]

print("\n--- PASSWORD AUDIT ---")

rule_names = [
    "Minimum 10 characters",
    "Uppercase and lowercase",
    "Contains a digit",
    "Contains a special symbol",
    "No spaces"
]

for name, result in zip(rule_names, rules):
    print(name, ":", "PASS" if result else "FAIL")

score = sum(rules)

print("Security Score:", score, "/5")

if score == 5:
    print("Password Strength: Strong")
elif score >= 3:
    print("Password Strength: Moderate")
else:
    print("Password Strength: Weak")