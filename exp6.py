from urllib.parse import urlparse
import re

url = input("Enter URL: ")

parsed = urlparse(url)
domain = parsed.netloc.split("@")[-1].split(":")[0]

keywords = ["login", "verify", "update", "secure", "bank"]

suspicious = False

for word in keywords:
    if word in url.lower():
        suspicious = True

if re.match(r"^\d+\.\d+\.\d+\.\d+$", domain):
    suspicious = True

if len(domain.split(".")) > 3:
    suspicious = True

if suspicious:
    print("Warning: Suspicious URL detected!")
else:
    print("URL appears safe.")
