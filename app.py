import os
from flask import Flask, render_template, request
from prometheus_flask_exporter import PrometheusMetrics
from urllib.parse import urlparse
import ipaddress
import re
import logging
from flask_wtf.csrf import CSRFProtect

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s: %(message)s"
)

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("CYBERSHIELD_SECRET_KEY")
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = True
csrf = CSRFProtect(app)
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024
metrics = PrometheusMetrics(app)
app.logger.setLevel(logging.INFO)
app.logger.info("CyberShield application initialized")
@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Content-Security-Policy"] = "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; frame-ancestors 'self'"
    return response

def scan_url(url):
    if not isinstance(url, str) or not url.strip():
        return "Invalid URL", "URL cannot be empty."

    if any(ord(char) < 32 or ord(char) == 127 for char in url):
        return "Invalid URL", "URL contains invalid control characters."

    url = url.strip()

    if len(url) > 2048:
        return "Invalid URL", "URL is too long."

    if any(char.isspace() for char in url):
        return "Invalid URL", "URL must not contain spaces."

    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            return "Invalid URL", "Only HTTP and HTTPS URLs are accepted."
        hostname = parsed.hostname

        if not hostname:
            return "Invalid URL", "Website hostname is missing."

        try:
            ipaddress.ip_address(hostname)
            is_ip = True
        except ValueError:
            is_ip = False

        warnings = []

        if parsed.scheme == "http":
            warnings.append("Website does not use HTTPS.")

        if is_ip:
            warnings.append("URL uses an IP address instead of a domain.")

        if "@" in parsed.netloc:
            warnings.append("URL contains an unusual @ symbol.")

        if hostname.startswith("xn--") or ".xn--" in hostname:
            warnings.append("Domain uses internationalized characters.")

        if re.search(r"https?://", parsed.path, re.IGNORECASE):
            warnings.append("URL contains a nested URL pattern.")

        if warnings:
            return "Suspicious", " ".join(warnings)

        return "No obvious warning detected", (
            "No basic suspicious URL patterns were identified. "
            "This does not guarantee that the website is safe."
        )

    except ValueError:
        return "Invalid URL", "Unable to parse the submitted URL."


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():
    url = request.form.get("url", "")
    result, message = scan_url(url)

    app.logger.info("URL scan completed: %s", result)

    return render_template(
        "index.html",
        result=result,
        message=message,
        submitted_url=url
    )


@app.route("/health")
def health():
    return {
        "status": "healthy",
        "application": "CyberShield"
    }

def analyze_message(message):
    if not message or not message.strip():
        return ["Please enter a message to analyze."]

    if len(message) > 5000:
        return ["Message is too long. Maximum 5000 characters allowed."]

    text = message.lower()
    findings = []

    # OTP and PIN requests
    if re.search(r'\b(otp|one.time password|upi pin)\b', text):
        findings.append(
            "Contains OTP or PIN-related language. Never share these secrets."
        )
    # Suspicious account security requests
    if re.search(
        r'\b(review your account|account security settings|'
        r'confirm your account details|unusual account activity)\b',
        text
    ):
        findings.append(
            "Contains an account-security request. Verify through the official service."
        )
    # KYC scam detection
    if re.search(
        r'\b(kyc update|update kyc|kyc expired|'
        r'kyc verification|complete kyc|re-kyc)\b',
        text
    ):
        findings.append(
            "Contains KYC-related language. Verify requests directly with your bank."
        )
    # UPI scam detection
    if re.search(
        r'\b(upi collect|collect request|'
        r'scan qr code to receive|'
        r'approve payment request|'
        r'upi payment pending)\b',
        text
    ):
        findings.append(
            "Contains a potentially suspicious UPI payment request."
        )
    # Fake job offer detection
    if re.search(
        r'\b(guaranteed job|job offer without interview|'
        r'work from home job|job registration fee|'
        r'pay to get job|employment processing fee)\b',
        text
    ):
        findings.append(
            "Contains potentially suspicious job offer language."
        )

    # Urgent threats
    if re.search(
       r'\b(urgent|immediately|account blocked|account suspended|'
       r'will be blocked|account will be blocked|expires today|'
       r'avoid suspension|verify your account)\b',
       text
   ):
       findings.append(
           "Uses urgency or account-threat language."
       )

    # Suspicious links
    if re.search(r'https?://|www\.', text):
        findings.append(
            "Contains a web link. Verify the destination before opening it."
        )
       # Suspicious link instructions
    if re.search(
        r'\b(click|tap|open|visit)\s+(this|the)\s+link\b',
        text
    ):
        findings.append(
            "Encourages the user to click or open a link."
        )
    # Payment requests
    if re.search(
        r'\b(pay now|send money|transfer money|processing fee|'
        r'registration fee|advance payment)\b',
        text
    ):
        findings.append(
            "Contains a payment request or fee-related language."
        )

    # Prize claims
    if re.search(
        r'\b(you won|winner|lottery|claim your prize|'
        r'free gift|congratulations)\b',
        text
    ):
        findings.append(
            "Contains prize or reward-related language."
        )

   
    return findings



@app.route("/analyze-message", methods=["POST"])
def analyze_message_route():
    message = request.form.get("message", "")

    findings = analyze_message(message)

    app.logger.info(
        "Scam message analysis completed. Findings: %d",
        len(findings)
    )
    # Calculate risk level
    if len(findings) == 0:
        risk_level = "LOW"
    elif len(findings) == 1:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    return render_template(
        "index.html",
        analysis_findings=findings,
        analyzed_message=message,
        risk_level=risk_level
    )
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)