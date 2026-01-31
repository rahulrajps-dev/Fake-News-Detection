import re
from sqlite3 import IntegrityError
from sys import setprofile
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from .scrap import scrape_bbc_article
from .scrap import scrape_bbc_article
from pydantic import ValidationError
from .models import MisclassifiedNews, Profile  
from pydoc import text
from pyexpat.errors import messages
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.shortcuts import render
from django.http import JsonResponse
from tensorflow.keras.preprocessing.sequence import pad_sequences
from .mlmodles import model, tokenizer, ps, stop_words
from django.contrib.auth.models import User
from django.contrib import messages
import json
from .lrst import predict_news
from .models import NewsArticleReal,NewsArticleFake
from django.contrib.auth import authenticate, login
import requests
from .models import Feedback,ContactMessage


def home(request):
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')
def index(request):
   url = "https://newsapi.org/v2/top-headlines?country=us&apiKey=88e77d4d8d0b49f085870fb9d220c779 "
   response = requests.get(url)
   news_articles = response.json().get('articles', [])

   return render(request, 'index.html', {'news_articles': news_articles})
def land(request):
    return render(request,'home.html')

def realnews(request):
    news_articles = NewsArticleReal.objects.all().order_by('-id')[:5]
    return render(request, 'real.html', {'news_articles': news_articles})
def fakenews(request):
    news_articles = NewsArticleFake.objects.all().order_by('-id')[:5]
    return render(request, 'fake.html', {'news_articles': news_articles})
def feedback(request):
    return render(request,'feedback.html')
def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if name and email and message:
            ContactMessage.objects.create(name=name, email=email, message=message)
            messages.success(request, "Your message has been sent successfully!")
            return redirect('contact')  # Redirect to prevent duplicate submissions
        else:
            messages.error(request, "All fields are required!")

    return render(request, "contact.html")
 
def fetch_news():
    API_KEY = "88e77d4d8d0b49f085870fb9d220c779"  # Replace with your API key
    URL = "https://newsapi.org/v2/top-headlines"
    PARAMS = {
        'country': 'us',  # Change to your preferred country (e.g., 'in' for India)
        'category': 'general',  # Options: general, business, health, sports, etc.
        'apiKey': API_KEY,
    }

    response = requests.get(URL, params=PARAMS)
    if response.status_code == 200:
        return response.json().get("articles", [])
    return []

def livenews(request):
    news_articles = fetch_news()
    return render(request, 'livenews.html', {'news_articles': news_articles})
    
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)  
            messages.success(request, "Login successful!")
            return redirect("home") 
        else:
            messages.error(request, "Invalid username or password.")
            return redirect("login")

    return render(request, "login.html")

def signupp(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')

        # Check if passwords match
        if password != password_confirm:
            messages.error(request, "Passwords do not match")
            return render(request, 'signup.html', {'username': username, 'email': email})

        # Check if all required fields are filled
        if not all([username, email, password]):
            messages.error(request, "Please fill all fields")
            return render(request, 'signup.html', {'username': username, 'email': email})

        # Manual Password Validation
        if not re.search(r'[a-z]', password):  
            messages.error(request, "Password must contain at least one lowercase letter.")
            return render(request, 'signup.html', {'username': username, 'email': email})
        
        if not re.search(r'[A-Z]', password):  
            messages.error(request, "Password must contain at least one uppercase letter.")
            return render(request, 'signup.html', {'username': username, 'email': email})
        
        if not re.search(r'[0-9]', password):  
            messages.error(request, "Password must contain at least one digit.")
            return render(request, 'signup.html', {'username': username, 'email': email})
        
        if not re.search(r'[@$!%*?&]', password):  
            messages.error(request, "Password must contain at least one special character (@$!%*?&).")
            return render(request, 'signup.html', {'username': username, 'email': email})

        # Check if password is strong using Django's built-in password validators
        try:
            validate_password(password)
        except ValidationError as e:
            messages.error(request, e.messages[0])
            return render(request, 'signup.html', {'username': username, 'email': email})

        # Check if username or email already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return render(request, 'signup.html', {'username': username, 'email': email})

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return render(request, 'signup.html', {'username': username, 'email': email})

        if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
            messages.error(request, "Please enter a valid email address containing '.com'")
            return render(request, 'signup.html', {'username': username, 'email': email})

        # Create user
        try:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()

            messages.success(request, "User registered successfully! You can now log in.")
            return redirect('login')  # Redirect to login page after successful registration
        except Exception:
            messages.error(request, "An error occurred during registration, please try again.")
            return render(request, 'signup.html', {'username': username, 'email': email})

    # Render signup form for GET request
    return render(request, 'signup.html')

def preprocessing(content):
    content = content.lower()
    content = content.split()
    content = [ps.stem(word) for word in content if word not in stop_words]
    content = " ".join(content)
    return content



def predict(request):
   
    if request.method == "POST":
        news_text = request.POST.get("news_text")
        result = predict_news(news_text)
        misclassified_text = news_text  

        if result == "✅ Real News":
            NewsArticleReal.objects.create(content=news_text)
        else:
            NewsArticleFake.objects.create(content=news_text)

        # Store result in session to show after redirect
        request.session["result"] = result

        return redirect("predict")

          # Redirect to the same view

    # Get session values and clear them after displaying
    result = request.session.pop("result", None)
    misclassified_text = request.session.pop("misclassified_text", None)

    return render(request, "predict.html", {"result": result, "misclassified_text": misclassified_text})

def report(request):
    if request.method == "POST":
        misclassified_text = request.POST.get("misclassified_text")
        actual_label = request.POST.get("actual_label")

        # Debugging: Check if fields are filled
        print(f"misclassified_text: {misclassified_text}")
        print(f"actual_label: {actual_label}")

        if misclassified_text and actual_label:
            MisclassifiedNews.objects.create(
                content=misclassified_text,
                correct_label=actual_label
            )
            messages.success(request, "✅ Misclassified news reported successfully!")
        else:
            messages.error(request, "❌ Missing information! Both fields are required.")

    return redirect('predict')

def feedback(request):
    print("Request Method:", request.method)  # Check if the request is POST

    if request.method == "POST":
        review_text = request.POST.get("review")
        print("Received Review:", review_text)  # Check if the review data is received

        if review_text:  # Ensure input is not empty
            feedback = Feedback.objects.create(review=review_text)
            print("Feedback Saved:", feedback)  # Check if it is stored in the database
            return redirect("review")  # Redirect after successful submission

    feedbacks = Feedback.objects.all().order_by("-created_at")  # Fetch all reviews
    print("Total Reviews in DB:", feedbacks.count())  # Check if database has records
    return render(request, "feedback.html", {"feedbacks": feedbacks})