import pytest
from src.string_utils import are_anagrams


def test_are_anagrams_positive():
    assert are_anagrams("listen", "silent") is True


def test_are_anagrams_negative():
    assert are_anagrams("hello", "world") is False


def test_are_anagrams_case_insensitive():
    assert are_anagrams("Listen", "Silent") is True


def test_are_anagrams_with_spaces():
    assert are_anagrams("Dormitory", "Dirty Room") is True


def test_are_anagrams_empty_strings():
    assert are_anagrams("", "") is True
