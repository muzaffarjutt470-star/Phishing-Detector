import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from features import extract_features


# Load dataset
data = pd.read_csv("data/dataset.csv")

# Extract URL features
X = pd.DataFrame(
    [extract_features(url) for url in data["url"]]
)

y = data["label"]


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))


# Create model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)


# Train
model.fit(X_train, y_train)


# Predict
predictions = model.predict(X_test)


# Metrics
accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions)
recall = recall_score(y_test, predictions)
f1 = f1_score(y_test, predictions)


print("\n===== MODEL PERFORMANCE =====")
print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1 Score : {f1:.4f}")

print("\n===== CLASSIFICATION REPORT =====")
print(classification_report(
    y_test,
    predictions,
    target_names=["Legitimate", "Suspicious"]
))

print("\n===== CONFUSION MATRIX =====")
print(confusion_matrix(y_test, predictions))


# Save model
joblib.dump(model, "models/phishing_detector.joblib")

print("\nModel saved successfully!")
