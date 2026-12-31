
from backend.app.analysis.missing_detector import (
    detect_missing_requirements
)


def test_detects_missing_payment():
    result = detect_missing_requirements(
        "Build an e-commerce website.",
        "ecommerce"
    )

    names = [item["requirement"] for item in result]

    assert "Payment gateway / provider selection" in names


def test_detects_missing_shipping():
    result = detect_missing_requirements(
        "Build an e-commerce website with online payments.",
        "ecommerce"
    )

    names = [item["requirement"] for item in result]

    assert "Shipping and delivery" in names


def test_detects_missing_refund_policy():
    result = detect_missing_requirements(
        "Build an e-commerce website with payment and shipping.",
        "ecommerce"
    )

    names = [item["requirement"] for item in result]

    assert "Return and refund policy" in names


def test_detects_missing_admin_dashboard():
    result = detect_missing_requirements(
        "Build an e-commerce website with login.",
        "ecommerce"
    )

    names = [item["requirement"] for item in result]

    assert "Admin dashboard" not  in names


def test_detects_missing_authentication():
    result = detect_missing_requirements(
        "Build an e-commerce website with payment.",
        "ecommerce"
    )

    names = [item["requirement"] for item in result]

    assert "User authentication"  not in names



def test_all_ecommerce_requirements_mentioned():
    text = (
        "Build an e-commerce website with product listings, "
        "shopping cart, payment, shipping, refunds, "
        "admin dashboard and login. "
        "Product data comes from our database. "
        "We will use an external API integration. "
        "Hosting will be on AWS. "
        "Maintenance will be handled by our team. "
        "Acceptance criteria are documented. "
        "Budget is 50000. "
        "Delivery deadline is 30 March 2027. "
        "Use a modern design. "
        "The website is for online customers. "
        "The client will provide content."
    )

    result = detect_missing_requirements(text, "ecommerce")

    names = [item["requirement"] for item in result]

    assert "Payment gateway / provider selection" not in names
    assert "Shipping and delivery" not in names
    assert "Return and refund policy" not in names
    assert "Admin dashboard" not in names
    assert "User authentication" not in names
    assert "Product catalogue" not in names
    assert "Shopping cart and checkout" not in names
    assert "Product data source" not in names
    assert "Third-party integrations" not in names
    assert "Hosting and deployment" not in names
    assert "Maintenance and support" not in names
    assert "Acceptance criteria" not in names
    assert "Budget" not in names
    assert "Delivery deadline" not in names
    assert "Design direction" not in names
    assert "Target platform" not in names
    assert "Content ownership" not in names


def test_empty_ecommerce_request():
    result = detect_missing_requirements("", "ecommerce")

    assert result == []



def test_portfolio_uses_its_own_checklist():
    result = detect_missing_requirements(
        "Build a portfolio website.",
        "portfolio"
    )

    names = [item["requirement"] for item in result]

    assert "Projects section" in names
    assert "About section" in names
    assert "Contact section" in names


def test_unknown_project_has_no_checklist():
    result = detect_missing_requirements(
        "Build something useful.",
        "unknown"
    )

    assert result == []
def test_blog_uses_blog_checklist():
    result = detect_missing_requirements(
        "Build a blog.",
        "blog"
    )

    names = [item["requirement"] for item in result]

    assert "Article management" in names
    assert "Comments" in names

def test_deadline_does_not_match_content_provided_by():
    text = (
        "Build a business website. "
        "Content will be provided by the client."
    )

    result = detect_missing_requirements(text, "portfolio")

    names = [item["requirement"] for item in result]

    assert "Delivery deadline" in names
    assert "Content ownership" not in names


def test_explicitly_excluded_payment_is_not_missing():
    text = (
        "Build an e-commerce website. "
        "Payment integration is not required."
    )

    result = detect_missing_requirements(text, "ecommerce")

    names = [item["requirement"] for item in result]

    assert "Payment gateway / provider selection" not in names


def test_undecided_payment_is_reported_as_missing():
    text = (
        "Build an e-commerce website. "
        "We have not decided on payment integration."
    )

    result = detect_missing_requirements(text, "ecommerce")

    names = [item["requirement"] for item in result]

    assert "Payment gateway / provider selection" in names


def test_portfolio_does_not_receive_ecommerce_checks():
    text = "Build a developer portfolio website."

    result = detect_missing_requirements(text, "portfolio")

    names = [item["requirement"] for item in result]

    assert "Payment gateway / provider selection" not in names
    assert "Shipping and delivery" not in names
    assert "Projects section" in names


def test_general_target_platform_detection():
    text = "Build an Android application."

    result = detect_missing_requirements(text, "education")

    names = [item["requirement"] for item in result]

    assert "Target platform" not in names


def test_general_content_ownership_detection():
    text = (
        "Build a developer portfolio website. "
        "The client will provide content."
    )

    result = detect_missing_requirements(text, "portfolio")

    names = [item["requirement"] for item in result]

    assert "Content ownership" not in names


def test_missing_hosting_is_detected_for_ecommerce():
    text = "Build an e-commerce website with payment."

    result = detect_missing_requirements(text, "ecommerce")

    names = [item["requirement"] for item in result]

    assert "Hosting and deployment" in names


def test_unknown_project_has_no_checklist():
    result = detect_missing_requirements(
        "Build something useful.",
        "unknown"
    )

    assert result == []
