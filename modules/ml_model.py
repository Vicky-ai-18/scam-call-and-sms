import pandas as pd
import numpy as np
import pickle
import os
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)


class ScamDetectionModel:
    """Machine Learning model for SMS scam detection"""
    
    def __init__(self, model_path=None, vectorizer_path=None):
        self.model = None
        self.vectorizer = None
        self.model_path = model_path
        self.vectorizer_path = vectorizer_path
        
        # Load model if paths provided
        if model_path and vectorizer_path:
            self.load_model()
    
    def preprocess_text(self, text):
        """Preprocess text for feature extraction"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters but keep spaces
        text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def train(self, data_path, test_size=0.2, random_state=42):
        """Train the scam detection model"""
        print("Loading training data...")
        df = pd.read_csv(data_path)
        
        print(f"Dataset size: {len(df)} samples")
        print(f"Scam messages: {len(df[df['label'] == 'scam'])}")
        print(f"Legitimate messages: {len(df[df['label'] == 'legitimate'])}")
        
        # Preprocess messages
        print("\nPreprocessing text...")
        df['processed_message'] = df['message'].apply(self.preprocess_text)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            df['processed_message'], 
            df['label'], 
            test_size=test_size, 
            random_state=random_state,
            stratify=df['label']
        )
        
        print(f"\nTraining set: {len(X_train)} samples")
        print(f"Test set: {len(X_test)} samples")
        
        # Create TF-IDF vectorizer
        print("\nCreating TF-IDF features...")
        self.vectorizer = TfidfVectorizer(
            max_features=3000,
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.8
        )
        
        X_train_tfidf = self.vectorizer.fit_transform(X_train)
        X_test_tfidf = self.vectorizer.transform(X_test)
        
        # Train Naive Bayes classifier
        print("\nTraining Naive Bayes classifier...")
        self.model = MultinomialNB(alpha=0.1)
        self.model.fit(X_train_tfidf, y_train)
        
        # Evaluate model
        print("\n" + "="*50)
        print("MODEL EVALUATION")
        print("="*50)
        
        y_pred = self.model.predict(X_test_tfidf)
        accuracy = accuracy_score(y_test, y_pred)
        
        print(f"\nAccuracy: {accuracy * 100:.2f}%")
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred, target_names=['legitimate', 'scam']))
        
        print("\nConfusion Matrix:")
        cm = confusion_matrix(y_test, y_pred)
        print(cm)
        
        return accuracy
    
    def predict(self, text):
        """Predict if text is scam or legitimate"""
        if self.model is None or self.vectorizer is None:
            raise ValueError("Model not trained or loaded. Please train or load a model first.")
        
        # Preprocess
        processed_text = self.preprocess_text(text)
        
        # Vectorize
        text_tfidf = self.vectorizer.transform([processed_text])
        
        # Predict
        prediction = self.model.predict(text_tfidf)[0]
        
        # Get probability scores
        probabilities = self.model.predict_proba(text_tfidf)[0]
        
        # Get class labels
        classes = self.model.classes_
        
        # Create probability dictionary
        prob_dict = {classes[i]: probabilities[i] for i in range(len(classes))}
        
        return {
            'prediction': prediction,
            'confidence': max(probabilities),
            'probabilities': prob_dict
        }
    
    def save_model(self, model_path=None, vectorizer_path=None):
        """Save trained model and vectorizer"""
        if model_path is None:
            model_path = self.model_path
        if vectorizer_path is None:
            vectorizer_path = self.vectorizer_path
        
        if self.model is None or self.vectorizer is None:
            raise ValueError("No model to save. Please train a model first.")
        
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        
        # Save model
        with open(model_path, 'wb') as f:
            pickle.dump(self.model, f)
        
        # Save vectorizer
        with open(vectorizer_path, 'wb') as f:
            pickle.dump(self.vectorizer, f)
        
        print(f"\nModel saved to: {model_path}")
        print(f"Vectorizer saved to: {vectorizer_path}")
    
    def load_model(self, model_path=None, vectorizer_path=None):
        """Load trained model and vectorizer"""
        if model_path is None:
            model_path = self.model_path
        if vectorizer_path is None:
            vectorizer_path = self.vectorizer_path
        
        if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
            raise FileNotFoundError("Model or vectorizer file not found.")
        
        # Load model
        with open(model_path, 'rb') as f:
            self.model = pickle.load(f)
        
        # Load vectorizer
        with open(vectorizer_path, 'rb') as f:
            self.vectorizer = pickle.load(f)
        
        print(f"Model loaded from: {model_path}")
        print(f"Vectorizer loaded from: {vectorizer_path}")


def train_model():
    """Convenience function to train and save model"""
    from config import Config
    
    # Initialize model
    model = ScamDetectionModel(
        model_path=Config.SMS_MODEL_PATH,
        vectorizer_path=Config.VECTORIZER_PATH
    )
    
    # Train
    data_path = os.path.join(Config.BASE_DIR, 'data', 'training_data.csv')
    accuracy = model.train(data_path)
    
    # Save
    model.save_model()
    
    print(f"\n✓ Model training complete! Accuracy: {accuracy * 100:.2f}%")
    
    return model


if __name__ == '__main__':
    # Train model when run directly
    train_model()
