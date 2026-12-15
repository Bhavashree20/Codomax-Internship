import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report,
    confusion_matrix
)
# 1. Load Dataset
df = pd.read_csv("train.csv")
print("=" * 50)
print("AMAZON PRODUCT REVIEW SENTIMENT ANALYSIS")
print("=" * 50)
# 2. Data Cleaning
df = df.drop_duplicates()
df = df.dropna(subset=["review_text", "label"])
df["review_text"] = df["review_text"].astype(str).str.strip()
df["label"] = df["label"].astype(str).str.lower().str.strip()
df = df[df["review_text"] != ""]
df = df[df["label"].isin(["positive", "negative"])]
print("\nDataset Shape:", df.shape)
print("\nSentiment Distribution:")
print(df["label"].value_counts())
# 3. Separate Features and Labels
X = df["review_text"]
y = df["label"]
# 4. Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print("\nTraining Samples:", len(X_train))
print("Testing Samples:", len(X_test))
# 5. Convert Text into Numerical Features
tfidf = TfidfVectorizer(stop_words="english", max_features=5000)
X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)
print("\nTF-IDF Conversion Completed!")
# 6. Train Machine Learning Model
model = LogisticRegression(max_iter=1000)
model.fit(X_train_tfidf, y_train)
print("\nModel Training Completed Successfully!")
# 7. Predict Test Data
y_pred = model.predict(X_test_tfidf)
# 8. Evaluate Model
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, pos_label="positive")
print("\nMODEL EVALUATION")
print("-" * 40)
print("Accuracy:", round(accuracy * 100, 2), "%")
print("Positive F1 Score:", round(f1, 4))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
# 9. Predict Custom Reviews
print("\nCUSTOM REVIEW PREDICTION")
print("-" * 40)
reviews = [
    "This product is amazing and works perfectly!",
    "Very bad quality. I am disappointed with this product."
]
for review in reviews:
    review_tfidf = tfidf.transform([review])
    prediction = model.predict(review_tfidf)[0]
    print("\nReview:", review)
    print("Predicted Sentiment:", prediction.upper())
# 10. Save Model and TF-IDF Vectorizer
joblib.dump(model, "sentiment_model.pkl")
joblib.dump(tfidf, "tfidf_vectorizer.pkl")
print("\nModel and TF-IDF Vectorizer Saved Successfully!")
print("\nSentiment Analysis Completed Successfully!")