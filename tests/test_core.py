from aisdk.core import get_greeting

def test_get_greeting():
    """Tests the get_greeting function."""
    assert get_greeting() == "Hello, AISDK!"