from django.urls import path
from . import views

app_name = 'greeting'
urlpatterns = [
    path('', views.home, name='home'),
]
