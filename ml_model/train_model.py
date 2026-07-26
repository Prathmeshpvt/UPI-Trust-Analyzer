import os
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Project root path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset path
csv_path = os.path.join(BASE_DIR, "dataset", "upi_dataset.csv")

# Load dataset
data = pd.read_csv(csv_path)

# Features
X = data.drop(["url", "fraud"], axis=1)

# Target
y = data["fraud"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train
model.fit(X_train, y_train)

# Prediction
pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, pred)

print(f"Model Accuracy: {accuracy*100:.2f}%")

# Save Model
model_path = os.path.join(BASE_DIR, "ml_model", "upi_model.pkl")
joblib.dump(model, model_path)

print("Model Saved Successfully!")