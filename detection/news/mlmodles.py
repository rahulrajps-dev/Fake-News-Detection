from tensorflow.keras.models import load_model
import pickle
from tensorflow.keras.preprocessing.text import tokenizer_from_json
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords


with open("news/models/logistic_model1.pkl", "rb") as model_file:
    model = pickle.load(model_file)  


with open('news/models/tfidf_vectorizer1.h5', 'rb') as f:
    tokenizer = pickle.load(f)

# Initialize the stemmer and stop words
ps = PorterStemmer()
stop_words = set(stopwords.words('english'))

def preprocess(content):
    content = content.lower()
    content = content.split()
    content = [ps.stem(word) for word in content if word not in stop_words]
    content = " ".join(content)
    return content
