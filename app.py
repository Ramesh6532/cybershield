
from flask import Flask, render_template, request
from urllib.parse import urlparse
import ipaddress
import re

app = Flask(__name__)

def scan_url(url):
    if not isinstance(url, str) or not url.strip():
        return "Invalid URL", "URL cannot be empty."

    url = url.strip()

    if len(url) > 2048:
        return "Invalid URL", "URL is too long."

    if any(ord(char) < 32 or ord(char) == 127 for char in url):
        return "Invalid URL", "URL contains invalid control characters."

    if any(char.isspace() for char in url):
        return "Invalid URL", "URL must not contain spaces."

    try:
        parsed = urlparse(url.strip())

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


if __name__ == "__main__":
    app.run(debug=True)
