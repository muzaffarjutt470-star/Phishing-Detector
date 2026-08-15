import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

DATASET = "data/realistic/url_features_clean.csv"
MODEL_FILE = "models/phishing_detector_realistic.joblib"

# Load dataset and model
df = pd.read_csv(DATASET)
model_data = joblib.load(MODEL_FILE)

model = model_data["model"]
features = model_data["features"]

X = df[features]
y = df["ClassLabel"]

# Same test split used during training
_, X_test, _, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

y_pred = model.predict(X_test)

# ==============================
# Confusion Matrix
# ==============================

cm = confusion_matrix(y_test, y_pred)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm
)

disp.plot()

plt.title("Phishing Detector - Confusion Matrix")
plt.xlabel("Predicted Label")
plt.ylabel("True Label")
plt.tight_layout()

plt.savefig(
    "confusion_matrix.png",
    dpi=200,
    bbox_inches="tight"
)

plt.close()

# ==============================
# Feature Importance
# ==============================

importance = pd.Series(
    model.feature_importances_,
    index=features
).sort_values()

importance.plot(kind="barh")

plt.title("Phishing Detector - Feature Importance")
plt.xlabel("Importance")
plt.ylabel("Feature")
plt.tight_layout()

plt.savefig(
    "feature_importance.png",
    dpi=200,
    bbox_inches="tight"
)

plt.close()

print("Graphs created successfully!")
print("Saved: confusion_matrix.png")
print("Saved: feature_importance.png")
