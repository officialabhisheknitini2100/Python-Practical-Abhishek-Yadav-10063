# Name: Abhishek Yadav
# Roll Number: 10063
# Unit: 1
# Question Number: 1.2
# Text Forensics & Password Policy Auditor

import re
from collections import Counter

def mask_personal_data(text):
    """Mask email addresses and phone-like number sequences."""
    text = re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
                  lambda m: m.group(0)[:2] + "***@***" + m.group(0)[m.group(0).rfind("."):],
                  text)
    return re.sub(r'\b\d{7,}\b', lambda m: m.group(0)[:2] + "*" * (len(m.group(0)) - 4) + m.group(0)[-2:], text)

def password_audit(password):
    checks = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a special symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password),
    }
    print("\nPASSWORD SECURITY AUDIT")
    for rule, passed in checks.items():
        print(f"{'[PASS]' if passed else '[FAIL]'} {rule}")
    score = sum(checks.values())
    print(f"Password strength: {score}/5")
    return score

def main():
    paragraph = input("Enter a multi-word paragraph: ").strip()
    password = input("Enter a candidate password: ")

    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    counts = Counter(
        "uppercase" if c.isupper() else
        "lowercase" if c.islower() else
        "digit" if c.isdigit() else
        "space" if c.isspace() else
        "special symbol"
        for c in paragraph
    )

    print("\nTEXT FORENSICS REPORT")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Character count:", len(paragraph))
    for category in ("uppercase", "lowercase", "digit", "special symbol", "space"):
        print(f"{category.title()}: {counts.get(category, 0)}")

    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in words]
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", reversed_words)
    print("Masked preview:", mask_personal_data(paragraph))
    password_audit(password)

if __name__ == "__main__":
    main()
