from src.main import count_vowels, is_palindrome, title_case_words

def test_count_vowels():
    assert count_vowels("aeiou") == 5
    assert count_vowels("bcd") == 0
    assert count_vowels("ApPlE") == 2

def test_is_palindrome():
    assert is_palindrome("Race car") is True
    assert is_palindrome("racecar") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("a") is True

def test_title_case_words():
    assert title_case_words("hello world") == "Hello World"
    assert title_case_words("  multiple   spaces ") == "Multiple Spaces"
    assert title_case_words("") == ""
