# Name: Arth Kumar Das
# Roll Number: RU-25-11807
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.2 - Text Forensics & Password Policy Auditor

import re
import string


def mask_sensitive(text):
    """Mask emails (keep first char + domain) and 10-digit phone numbers."""
    def mask_email(m):
        user, domain = m.group(0).split("@")
        return user[0] + "*" * (len(user) - 1) + "@" + domain

    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", mask_email, text)
    text = re.sub(r"\b(\d{2})\d{6}(\d{2})\b", r"\1******\2", text)
    return text


def text_report(paragraph):
    words = [w.strip(string.punctuation) for w in paragraph.split()]
    words = [w for w in words if w]
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper = sum(c.isupper() for c in paragraph)
    lower = sum(c.islower() for c in paragraph)
    digits = sum(c.isdigit() for c in paragraph)
    spaces = sum(c.isspace() for c in paragraph)
    special = len(paragraph) - upper - lower - digits - spaces

    palindromes = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    reversed_words = [w[::-1] for w in words]

    print("\n----- TEXT FORENSICS REPORT -----")
    print(f"Word count      : {len(words)}")
    print(f"Sentence count  : {len(sentences)}")
    print("Character breakdown:")
    print(f"  Uppercase     : {upper}")
    print(f"  Lowercase     : {lower}")
    print(f"  Digits        : {digits}")
    print(f"  Special       : {special}")
    print(f"  Spaces        : {spaces}")
    print(f"Palindrome words: {palindromes if palindromes else 'None'}")
    print(f"Reversed words  : {' '.join(reversed_words)}")
    print(f"Whole text reversed (slicing): {paragraph[::-1]}")
    print(f"Masked preview  : {mask_sensitive(paragraph)}")


def password_audit(pwd):
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Has uppercase AND lowercase", any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Has a digit", any(c.isdigit() for c in pwd)),
        ("Has a symbol", any(c in string.punctuation for c in pwd)),
        ("No spaces", " " not in pwd),
    ]
    score = 0
    print("\n----- PASSWORD POLICY AUDIT -----")
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
        score += ok
    labels = {0: "Very Weak", 1: "Very Weak", 2: "Weak", 3: "Fair", 4: "Strong", 5: "Excellent"}
    print(f"Strength score: {score}/5 ({labels[score]})")


def main():
    paragraph = input("Enter a multi-word paragraph:\n> ")
    password = input("Enter a candidate password: ")
    text_report(paragraph)
    password_audit(password)


if __name__ == "__main__":
    main()
