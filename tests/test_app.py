from app import placeholder, hello


def test_placeholder():
    assert placeholder() is None


def test_hello():
    assert hello("Ana") == "Hello, Ana!"
