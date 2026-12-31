"""Detect possible phishing URLs using common warning signs."""
import ipaddress
from urllib.parse import urlsplit

SUSPICIOUS_WORDS = ["login", "verify", "secure", "account", "update", "confirm",
                    "password", "bank", "signin", "free", "bonus", "suspended"]
SHORTENERS = ["bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd", "ow.ly"]


def is_ip(host):
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False


def check_url(url):
    """Return (score, list of reasons). A higher score means more suspicious."""
    if "://" not in url:
        url = "http://" + url
    parts = urlsplit(url)
    host = (parts.hostname or "").rstrip(".")
    if not host:
        raise ValueError("No domain found in the URL")

    findings = []  # (points, reason)
    if is_ip(host):
        findings.append((3, "IP address used instead of a domain name"))
    elif len(host.removeprefix("www.").split(".")) > 3:
        findings.append((2, "Too many subdomains"))
    if "@" in parts.netloc:
        findings.append((3, "'@' symbol hides the real destination"))
    if "xn--" in host:
        findings.append((2, "Punycode domain (possible look-alike letters)"))
    if host in SHORTENERS:
        findings.append((2, "URL shortener hides the destination"))
    if host.count("-") >= 2:
        findings.append((1, "Several hyphens in the domain"))
    if parts.scheme != "https":
        findings.append((1, "Does not use HTTPS"))
    if len(url) > 75:
        findings.append((1, "Very long URL"))
    words = [w for w in SUSPICIOUS_WORDS if w in url.lower()]
    if words:
        findings.append((min(len(words), 3), "Suspicious words: " + ", ".join(words)))

    return sum(p for p, _ in findings), [r for _, r in findings]


def verdict(score):
    if score >= 5:
        return "LIKELY PHISHING"
    if score >= 3:
        return "SUSPICIOUS"
    return "NO STRONG WARNING SIGNS"


def main():
    print("Phishing URL Detector")
    url = input("Enter a URL: ").strip()
    try:
        score, reasons = check_url(url)
    except ValueError as error:
        print("Invalid URL:", error)
        return
    print(f"\nResult: {verdict(score)} (score {score})")
    for reason in reasons:
        print(" -", reason)


if __name__ == "__main__":
    main()
