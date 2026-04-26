from django.urls import path
from .views import CartView, AddToCart, RemoveFromCart

urlpatterns = [
    path('', CartView.as_view(), name='cart'),
    path('add/<int:product_id>/', AddToCart.as_view(), name='cart_add'),
    path('remove/<int:product_id>/', RemoveFromCart.as_view(), name='cart_remove'),
]