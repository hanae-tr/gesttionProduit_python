from django.urls import path
from .views import OrdersList, OrderDetail, CreateOrder

urlpatterns = [
    path('', OrdersList.as_view(), name='orders'),
    path('<int:order_id>/', OrderDetail.as_view(), name='order_detail'),
    path('create/', CreateOrder.as_view(), name='order_create'),
]