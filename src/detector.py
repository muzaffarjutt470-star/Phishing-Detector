import math
import re
import joblib
import pandas as pd
from urllib.parse import urlparse


MODEL_FILE = "models/phishing_detector_realistic.joblib"

model_data = joblib.load(MODEL_FILE)
model = model_data["model"]
features = model_data["features"]
tld_lookup = model_data["tld_lookup"]

def extract_features(url):
    parsed = urlparse(url)

    hostname = parsed.hostname or ""
    path = parsed.path or ""
    query = parsed.query or ""

    url_length = len(url)

    has_ip_address = int(
        bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", hostname))
    )

    dot_count = url.count(".")
    https_flag = int(parsed.scheme.lower() == "https")

    if url:
        probabilities = [
            url.count(char) / len(url)
            for char in set(url)
        ]

        url_entropy = -sum(
            p * math.log2(p)
            for p in probabilities
        )
    else:
        url_entropy = 0

    tokens = re.split(r"[/?.=&_\-:]+", url)
    tokens = [token for token in tokens if token]

    token_count = len(tokens)

    subdomain_count = max(
        0,
        len(hostname.split(".")) - 2
    )

    query_param_count = len(
        [x for x in query.split("&") if x]
    )

    tld = hostname.split(".")[-1] if "." in hostname else ""
    tld_length = len(tld)
    tld_popularity = tld_lookup.get(tld, 0)
    path_length = len(path)

    has_hyphen_in_domain = int("-" in hostname)

    number_of_digits = sum(
        char.isdigit()
        for char in url
    )

    suspicious_extensions = (
        ".exe",
        ".scr",
        ".zip",
        ".rar",
        ".bat",
        ".cmd",
        ".msi"
    )

    suspicious_file_extension = int(
        any(
            path.lower().endswith(ext)
            for ext in suspicious_extensions
        )
    )

    domain_name_length = len(hostname)

    percentage_numeric_chars = (
        number_of_digits / len(url) * 100
        if url
        else 0
    )

    values = {
        "url_length": url_length,
        "has_ip_address": has_ip_address,
        "dot_count": dot_count,
        "https_flag": https_flag,
        "url_entropy": url_entropy,
        "token_count": token_count,
        "subdomain_count": subdomain_count,
        "query_param_count": query_param_count,
        "tld_length": tld_length,
        "path_length": path_length,
        "has_hyphen_in_domain": has_hyphen_in_domain,
        "number_of_digits": number_of_digits,
        "tld_popularity": tld_popularity,
        "suspicious_file_extension": suspicious_file_extension,
        "domain_name_length": domain_name_length,
        "percentage_numeric_chars": percentage_numeric_chars
    }

    return pd.DataFrame(
        [[values[feature] for feature in features]],
        columns=features
    )


print("===================================")
print(" AI Phishing Detection System")
print("===================================")
print(" Developer: MUZAFFAR MUSHTAQ")
print(" Project #1 - Phishing URL Detection")
print("===================================")


while True:
    url = input("\nEnter URL (or type exit): ").strip()

    if url.lower() == "exit":
        print("Exiting...")
        break

    if not url:
        print("Please enter a URL.")
        continue

    try:
        X = extract_features(url)

        prediction = model.predict(X)[0]
        probabilities = model.predict_proba(X)[0]

        confidence = max(probabilities) * 100

        print("\n----- RESULT -----")

        if prediction == 0:
            print("⚠ Phishing / Suspicious URL")
        else:
            print("✅ Likely Legitimate URL")

        print(f"Confidence: {confidence:.2f}%")

    except Exception as error:
        print(f"Error: {error}")
