from django.urls import path
from . import views

urlpatterns = [
    path('', views.land, name='index'),
     path('home/', views.index, name='home'),
    path('contact/',views.contact,name='contact'),
    path('predict/',views.predict,name='predict'),
    path('real/',views.realnews,name='real'),
     path('fake/',views.fakenews,name='fake'),
    path('login/',views.login_view,name='login'),
    path('signup/',views.signupp,name='signup'),
     path('report/',views.report,name='report'),
      path('land/',views.land,name='land'),
      path('live/',views.livenews,name='live'),
    path('about/',views.about,name='about'),
    path('feedback/',views.feedback,name='review'),
]
