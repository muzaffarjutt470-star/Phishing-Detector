import random
import pandas as pd

legitimate_domains = [
    "google.com",
    "github.com",
    "python.org",
    "wikipedia.org",
    "mozilla.org",
    "microsoft.com",
    "ubuntu.com",
    "debian.org",
    "kernel.org",
    "stackoverflow.com"
]

suspicious_patterns = [
    "login-{domain}",
    "verify-{domain}",
    "secure-{domain}",
    "account-{domain}",
    "update-{domain}",
    "confirm-{domain}",
    "signin-{domain}",
    "password-{domain}"
]

rows = []

# Legitimate examples
for _ in range(1000):
    domain = random.choice(legitimate_domains)

    paths = [
        "",
        "/",
        "/about",
        "/docs",
        "/download",
        "/products",
        "/support",
        "/blog"
    ]

    url = "https://" + domain + random.choice(paths)

    rows.append({
        "url": url,
        "label": 0
    })


# Suspicious examples
for _ in range(1000):
    domain = random.choice(legitimate_domains)

    pattern = random.choice(suspicious_patterns)
    fake_subdomain = pattern.format(domain=domain)

    paths = [
        "/login",
        "/verify-account",
        "/secure-login",
        "/account/update",
        "/password/reset",
        "/confirm"
    ]

    url = (
        "http://"
        + fake_subdomain
        + random.choice(paths)
        + "?session="
        + str(random.randint(10000, 99999))
    )

    rows.append({
        "url": url,
        "label": 1
    })


random.shuffle(rows)

df = pd.DataFrame(rows)

df.to_csv("data/dataset.csv", index=False)

print("Dataset created successfully!")
print(f"Total samples: {len(df)}")
print(f"Legitimate: {(df['label'] == 0).sum()}")
print(f"Suspicious: {(df['label'] == 1).sum()}")
