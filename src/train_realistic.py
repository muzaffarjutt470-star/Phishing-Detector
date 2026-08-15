import pandas as pd
import joblib

from urllib.parse import urlparse

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix
)

# Dataset
DATASET = "data/realistic/url_features_clean.csv"
MODEL = "models/phishing_detector_realistic.joblib"

# Load data
df = pd.read_csv(DATASET)

# Create TLD lookup from the dataset
def get_tld(url):
    hostname = urlparse(str(url)).hostname or ""
    return hostname.split(".")[-1].lower()

df["TLD"] = df["URL"].apply(get_tld)

tld_lookup = (
    df.groupby("TLD")["tld_popularity"]
    .mean()
    .round()
    .astype(int)
    .to_dict()
)

# Features
features = [
    "url_length",
    "has_ip_address",
    "dot_count",
    "https_flag",
    "url_entropy",
    "token_count",
    "subdomain_count",
    "query_param_count",
    "tld_length",
    "path_length",
    "has_hyphen_in_domain",
    "number_of_digits",
    "tld_popularity",
    "suspicious_file_extension",
    "domain_name_length",
    "percentage_numeric_chars"
]

X = df[features]
y = df["ClassLabel"]

print("Total samples:", len(df))
print("Features:", len(features))
print("TLDs learned:", len(tld_lookup))

# Train/Test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

# Random Forest
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    n_jobs=-1,
    class_weight="balanced"
)

print("\nTraining model...")
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

# Metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)
f1 = f1_score(y_test, y_pred, zero_division=0)
roc_auc = roc_auc_score(y_test, y_prob)

print("\n===== MODEL PERFORMANCE =====")
print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1 Score : {f1:.4f}")
print(f"ROC-AUC  : {roc_auc:.4f}")

print("\n===== CLASSIFICATION REPORT =====")
print(classification_report(y_test, y_pred))

print("\n===== CONFUSION MATRIX =====")
print(confusion_matrix(y_test, y_pred))

# Save model + feature list + TLD lookup
model_data = {
    "model": model,
    "features": features,
    "tld_lookup": tld_lookup
}

joblib.dump(model_data, MODEL)

print(f"\nModel saved successfully: {MODEL}")
print("TLD lookup saved successfully!")
