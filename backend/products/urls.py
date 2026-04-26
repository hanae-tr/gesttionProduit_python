from django.urls import path
from .views import ProductsListe
urlpatterns = [
    path('',ProductsListe.as_view(),name='products'),
]