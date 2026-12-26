import re
from app import app, analyze_message, scan_url

app.config["SECRET_KEY"] = "test-only-secret-key"

def get_csrf_token(client):
    response = client.get("/")
    match = re.search(
        rb'name="csrf_token" value="([^"]+)"',
        response.data
    )
    return match.group(1).decode()

def test_empty_message():
    result = analyze_message("")
    assert result == ["Please enter a message to analyze."]


def test_kyc_scam():
    result = analyze_message(
        "Your KYC has expired. Update KYC immediately."
    )
    assert any("KYC-related language" in finding for finding in result)


def test_upi_scam():
    result = analyze_message(
        "Your UPI payment is pending. Approve the collect request."
    )
    assert any("UPI payment request" in finding for finding in result)


def test_fake_job_scam():
    result = analyze_message(
        "Guaranteed job offer. Pay job registration fee."
    )
    assert any("job offer language" in finding for finding in result)
def test_high_risk_message():
    result = analyze_message(
        "URGENT! Your account will be blocked. "
        "Click this link immediately."
    )
    assert len(result) >= 2
def test_normal_message():
    result = analyze_message(
        "Hello, how are you? Have a nice day."
    )
    assert result == []
def test_message_too_long():
    result = analyze_message("A" * 5001)
    assert result == [
        "Message is too long. Maximum 5000 characters allowed."
    ]
def test_invalid_url():
    status, message = scan_url("")
    assert status == "Invalid URL"
    assert message == "URL cannot be empty."
def test_safe_https_url():
    status, message = scan_url("https://example.com")
    assert status == "No obvious warning detected"
def test_suspicious_http_url():
    status, message = scan_url("http://example.com")

    assert status == "Suspicious"
    assert "does not use HTTPS" in message
def test_ip_address_url():
    status, message = scan_url("http://192.168.1.1")

    assert status == "Suspicious"
    assert "IP address" in message
def test_url_with_at_symbol():
    status, message = scan_url("https://example.com@fake.com")

    assert status == "Suspicious"
    assert "@" in message
def test_internationalized_domain_url():
    status, message = scan_url("https://xn--e1afmkfd.com")

    assert status == "Suspicious"
    assert "internationalized characters" in message
def test_nested_url():
    status, message = scan_url(
        "https://example.com/https://fake.com"
    )

    assert status == "Suspicious"
    assert "nested URL pattern" in message
def test_unsupported_url_scheme():
    status, message = scan_url("ftp://example.com")

    assert status == "Invalid URL"
    assert "Only HTTP and HTTPS" in message
def test_missing_hostname():
    status, message = scan_url("https:///")

    assert status == "Invalid URL"
    assert message == "Website hostname is missing."
def test_url_with_spaces():
    status, message = scan_url("https://example .com")

    assert status == "Invalid URL"
    assert message == "URL must not contain spaces."
def test_url_too_long():
    url = "https://" + ("a" * 2050) + ".com"

    status, message = scan_url(url)

    assert status == "Invalid URL"
    assert message == "URL is too long."
def test_url_with_control_character():
    status, message = scan_url("https://example.com\n")

    assert status == "Invalid URL"
    assert message == "URL contains invalid control characters."
def test_health_endpoint():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"
    assert response.json["application"] == "CyberShield"
def test_home_page():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"CyberShield" in response.data
def test_scan_route():
    client = app.test_client()

    response = client.post(
    "/scan",
    data={
        "url": "https://example.com",
        "csrf_token": get_csrf_token(client)
    }
)

    assert response.status_code == 200
    assert b"No obvious warning detected" in response.data
def test_analyze_message_route():
    client = app.test_client()

    response = client.post(
    "/analyze-message",
    data={
        "message": "URGENT! Your account will be blocked. Click this link immediately.",
        "csrf_token": get_csrf_token(client)
    }
)

    assert response.status_code == 200
    assert b"HIGH" in response.data
    assert b"Analysis Results" in response.data
def test_medium_risk_message():
    result = analyze_message(
        "Your account security settings need attention. "
        "Please review your account details soon."
    )

    assert len(result) == 1
    assert "account-security request" in result[0]


def test_medium_risk_message_route():
    client = app.test_client()

    response = client.post(
    "/analyze-message",
    data={
        "message": (
            "Your account security settings need attention. "
            "Please review your account details soon."
        ),
        "csrf_token": get_csrf_token(client)
    }
)

    assert response.status_code == 200
    assert b"MEDIUM" in response.data