import os

ENTRY = (
    "LOVE YOU KIDDO STOP ASKING GRANDMA HOW TO TEXT STOP I HAVE BEEN "
    "TYPING THIS SINCE TUESDAY STOP THE CAPS LOCK IS STUCK AND SO AM I "
    "SEND SNACKS AND THE GOOD COOKIES - GRANDPA"
)


# Construction notes (grandpa-line):
# - The whole text is in caps because the caps lock is genuinely stuck,
#   and grandpa has decided the stuck key is now part of the message.
# - 'STOP' is borrowed from telegram language he still trusts more
#   than the send button; each STOP is a paragraph break in his head.
# - Typing since Tuesday gives the one-liner an absurdly exact effort
#   receipt: this short text cost him most of a week.
# - The snack demand narrows to 'the good cookies' because grandpa
#   has opinions about snacks and zero interest in softening them.
MAX_CHARS = 200


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert "\n" not in text, "entry must stay on one line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
