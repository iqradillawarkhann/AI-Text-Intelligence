
MAX_TEXT_LENGTH = 10000


def validate_text(text: str) -> str:
    """
    Validate user-provided text.

    Preconditions:
        - Input may be any Python object.

    Postconditions:
        - Returns cleaned text if valid.
        - Raises an appropriate exception if invalid.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    text = text.strip()

    if not text:
        raise ValueError("Text cannot be empty.")

    if len(text) > MAX_TEXT_LENGTH:
        raise ValueError(
            f"Text cannot exceed {MAX_TEXT_LENGTH} characters."
        )

    return text
