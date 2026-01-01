import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os

DATA_PATH = "data/ingredients.csv"
MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "ing_pipeline.joblib")

os.makedirs(MODEL_DIR, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Convert text to lowercase
df['ingredient'] = df['ingredient'].str.lower()
df['effect'] = df['effect'].str.lower()

# Features and target
X = df['ingredient']
y = df['effect']


# Train-test split (small dataset, no stratify)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# Build pipeline
pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(ngram_range=(1,2), max_features=2000)),
    ('clf', LogisticRegression(max_iter=1000))
])

# Train model
pipeline.fit(X_train, y_train)

# Evaluate
preds = pipeline.predict(X_test)
print("Accuracy:", accuracy_score(y_test, preds))
print(classification_report(y_test, preds))

# Save model
joblib.dump(pipeline, MODEL_PATH)
print(f"Model saved to {MODEL_PATH}")

