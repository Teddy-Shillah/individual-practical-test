# string_tools.py
"""Simple string utilities: count_vowels and is_palindrome."""

VOWELS = set("aeiouAEIOU")

def count_vowels(text: str) -> int:
    """Count the number of vowels in the given text."""
    return sum(1 for ch in text if ch in VOWELS)

def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome (ignoring case and punctuation)."""
    import re
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
    return cleaned == cleaned[::-1]



# main_string.py


if __name__ == "__main__":
    text = input("Enter text: ")
    print("Vowel count:", count_vowels(text))
    print("Is palindrome?", is_palindrome(text))
