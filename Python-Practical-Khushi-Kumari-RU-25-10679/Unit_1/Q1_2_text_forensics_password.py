# Name: Khushi Kumari
# Roll Number: RU-25-10679
# Unit: 1
# Question Number: 1.2
# Text Forensics & Password Policy Auditor

import re
from collections import Counter

def mask_contact(text):
    """Mask email addresses and phone numbers in a preview."""
    text = re.sub(r'[\w.-]+@[\w.-]+\.\w+', '[EMAIL MASKED]', text)
    text = re.sub(r'\b\d{10}\b', 'XXXXXX' + text[-4:], text)
    return text

def password_audit(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a special symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password)
    }
    print("\nPASSWORD SECURITY AUDIT")
    for rule, passed in rules.items():
        print(f"{'PASS' if passed else 'FAIL'} - {rule}")
    score = sum(rules.values())
    print(f"Password strength: {score}/5")
    return score

def main():
    paragraph = input("Enter a multi-word paragraph:\n")
    password = input("\nEnter a candidate password: ")

    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r'[.!?]+', paragraph) if s.strip()]
    counts = Counter()
    for char in paragraph:
        if char.isupper():
            counts["Uppercase"] += 1
        elif char.islower():
            counts["Lowercase"] += 1
        elif char.isdigit():
            counts["Digits"] += 1
        elif char.isspace():
            counts["Spaces"] += 1
        else:
            counts["Special symbols"] += 1

    print("\nTEXT FORENSICS REPORT")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Character breakdown:", dict(counts))

    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
    reversed_words = [w[::-1] for w in words]
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", reversed_words)
    print("Masked preview:", mask_contact(paragraph))
    password_audit(password)

if __name__ == "__main__":
    main()
