import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Load extended dataset (your dataset path)
df = pd.read_csv("career_prediction_extended.csv")

# Target
y = df["Recommended_Career"]
X = df.drop(columns=["Recommended_Career"])

# Updated feature lists
numeric_features = ["Age", "Study_Hours"]
categorical_features = ["Programming_Skills", "Math_Skills", "Communication", "Creativity", "Interests"]

# Preprocessing
preprocess = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numeric_features),
        ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), categorical_features),
    ]
)

# Model pipeline
pipeline = Pipeline([
    ("preprocess", preprocess),
    ("model", RandomForestClassifier(
        n_estimators=500,
        max_depth=22,
        min_samples_split=4,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=42
    ))
])

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Fit model
pipeline.fit(X_train, y_train)

# Predictions
y_pred = pipeline.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

# Output results
print("Accuracy:", accuracy)
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# Save trained pipeline
joblib.dump(pipeline, "career_pipeline.pkl")
print("\nSaved model as career_pipeline.pkl")

print(f"Model accuracy: {accuracy*100:.2f}%")
