import pickle
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

# Load the trained model
model_path = "news/models/logistic_model.h5"  # Update the path as per your project
vectorizer_path = "news/models/tfidf_vectorizer.h5"  # If using TF-IDF

with open(model_path, 'rb') as file:
    model = pickle.load(file)

with open(vectorizer_path, 'rb') as file:
    vectorizer = pickle.load(file)

def predict_news(news_text):
    """Predict if the news is real or fake"""
    transformed_text = vectorizer.transform([news_text])
    prediction = model.predict(transformed_text)
    
    return "✅ Real News" if prediction[0] == 1 else "❌ Fake News"
