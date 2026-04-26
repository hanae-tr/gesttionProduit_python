from django.shortcuts import render, redirect
from django.views import View
from .models import Order

class OrdersList(View):
    def get(self, request):
        orders = Order.objects.filter(user=request.user)
        return render(request, 'orders/orders_list.html', {'orders': orders})

class OrderDetail(View):
    def get(self, request, order_id):
        order = Order.objects.get(id=order_id, user=request.user)
        return render(request, 'orders/order_detail.html', {'order': order})

class CreateOrder(View):
    def post(self, request):
        cart = request.session.get('cart', {})
        if cart:
            order = Order.objects.create(user=request.user, items=cart)
            request.session['cart'] = {}
            return redirect('order_detail', order_id=order.id)
        return redirect('cart')