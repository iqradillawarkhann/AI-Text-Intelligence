
import pytest
from intelligence.validation import validate_text


def test_valid_text():
    assert validate_text("Hello World") == "Hello World"


def test_text_removes_extra_spaces():
    assert validate_text("  Hello World  ") == "Hello World"


def test_empty_text():
    with pytest.raises(ValueError):
        validate_text("")


def test_whitespace_text():
    with pytest.raises(ValueError):
        validate_text("     ")


def test_non_string_input():
    with pytest.raises(TypeError):
        validate_text(123)


def test_maximum_length_text():
    text = "a" * 10000
    assert validate_text(text) == text


def test_text_exceeding_limit():
    text = "a" * 10001

    with pytest.raises(ValueError):
        validate_text(text)
