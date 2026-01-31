from django.db import models

# Create your models here.
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # Add other fields as necessary, e.g.:
    # bio = models.TextField()
    # profile_picture = models.ImageField(upload_to='profile_pics/')
    
    def __str__(self):
        return self.user.username



class NewsArticleFake(models.Model):
    
    content = models.TextField()

    def __str__(self):
        return self.content
    
class NewsArticleReal(models.Model):
    
    content = models.TextField()

    def __str__(self):
        return self.content
class MisclassifiedNews(models.Model):
    content = models.TextField()
    correct_label = models.CharField(max_length=20)  # ✅ Real News / ❌ Fake News
    reported_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.correct_label} - {self.content[:50]}"

class News(models.Model):
    name=models.TextField()
class Feedback(models.Model):
    
    review = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)  # Saves timestamp
        

    def __str__(self):
        return f"{self.review[:30]}"
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} - {self.email}"