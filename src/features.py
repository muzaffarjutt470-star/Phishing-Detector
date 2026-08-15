import re
from urllib.parse import urlparse


def extract_features(url):
    parsed = urlparse(url)

    hostname = parsed.netloc
    path = parsed.path

    features = {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "path_length": len(path),
        "dots": url.count("."),
        "hyphens": url.count("-"),
        "slashes": url.count("/"),
        "question_marks": url.count("?"),
        "equal_signs": url.count("="),
        "at_symbol": url.count("@"),
        "digits": sum(c.isdigit() for c in url),
        "https": int(parsed.scheme.lower() == "https"),
        "has_ip": int(bool(
            re.search(
                r"(\d{1,3}\.){3}\d{1,3}",
                hostname
            )
        )),
        "has_login_word": int(
            any(word in url.lower()
                for word in ["login", "signin", "verify", "account"])
        ),
        "has_security_word": int(
            any(word in url.lower()
                for word in ["secure", "security", "confirm", "update"])
        ),
    }

    return features

