from django.urls import path
from .views import UserProfile, RegisterView

urlpatterns = [
    path('profile/', UserProfile.as_view(), name='profile'),
    path('register/', RegisterView.as_view(), name='register'),
]