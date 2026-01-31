from django.contrib import admin
from .models import NewsArticleFake,NewsArticleReal,MisclassifiedNews,Feedback,ContactMessage

admin.site.register(NewsArticleFake)
admin.site.register(NewsArticleReal)
admin.site.register(MisclassifiedNews)
admin.site.register(Feedback)
admin.site.register(ContactMessage)

