
from backend.app.validation.contradiction_checker import detect_contradictions


def test_payment_contradiction():
    text = (
        "The website must support payment integration. "
        "Payment integration is not required."
    )

    result = detect_contradictions(text)

    assert len(result) > 0


def test_login_contradiction():
    text = (
        "Users must log in. "
        "Login is not required."
    )

    result = detect_contradictions(text)

    assert len(result) > 0


def test_mobile_app_contradiction():
    text = (
        "Build a mobile application. "
        "No mobile app is required."
    )

    result = detect_contradictions(text)

    assert len(result) > 0


def test_no_contradiction():
    text = (
        "Build an e-commerce website with product listings "
        "and a customer dashboard."
    )

    result = detect_contradictions(text)

    assert len(result) == 0


def test_single_exclusion_not_contradiction():
    text = "Payment integration is not required."

    result = detect_contradictions(text)

    assert len(result) == 0
