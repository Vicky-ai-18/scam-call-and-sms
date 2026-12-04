"""
Train the scam detection model
Run this script to train the ML model before starting the application
"""
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pandas as pd
import numpy as np
import pickle
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# Ensure models directory exists
os.makedirs('models', exist_ok=True)

print("="*60)
print("SCAM DETECTION MODEL TRAINING")
print("="*60)

# Load data
print("\n1. Loading training data...")
df = pd.read_csv('data/training_data.csv')
print(f"   ✓ Loaded {len(df)} samples")
print(f"   - Scam messages: {len(df[df['label'] == 'scam'])}")
print(f"   - Legitimate messages: {len(df[df['label'] == 'legitimate'])}")

# Preprocess
print("\n2. Preprocessing text...")
def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    text = ' '.join(text.split())
    return text

df['processed'] = df['message'].apply(preprocess)
print("   ✓ Text preprocessing complete")

# Split data
print("\n3. Splitting dataset...")
X_train, X_test, y_train, y_test = train_test_split(
    df['processed'], 
    df['label'], 
    test_size=0.2, 
    random_state=42,
    stratify=df['label']
)
print(f"   ✓ Training set: {len(X_train)} samples")
print(f"   ✓ Test set: {len(X_test)} samples")

# Create TF-IDF features
print("\n4. Creating TF-IDF features...")
vectorizer = TfidfVectorizer(
    max_features=3000,
    ngram_range=(1, 2),
    min_df=2,
    max_df=0.8
)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)
print(f"   ✓ Feature matrix shape: {X_train_tfidf.shape}")

# Train model
print("\n5. Training Naive Bayes classifier...")
model = MultinomialNB(alpha=0.1)
model.fit(X_train_tfidf, y_train)
print("   ✓ Model training complete")

# Evaluate
print("\n6. Evaluating model...")
y_pred = model.predict(X_test_tfidf)
accuracy = accuracy_score(y_test, y_pred)

print("\n" + "="*60)
print("MODEL EVALUATION RESULTS")
print("="*60)
print(f"\n✓ Accuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['legitimate', 'scam']))

# Save model
print("\n7. Saving model and vectorizer...")
with open('models/sms_classifier.pkl', 'wb') as f:
    pickle.dump(model, f)
print("   ✓ Model saved to: models/sms_classifier.pkl")

with open('models/vectorizer.pkl', 'wb') as f:
    pickle.dump(vectorizer, f)
print("   ✓ Vectorizer saved to: models/vectorizer.pkl")

print("\n" + "="*60)
print("✓ MODEL TRAINING COMPLETE!")
print("="*60)
print("\nYou can now run the application with: python app.py")
