from django.shortcuts import render, redirect
from django.views import View

class CartView(View):
    def get(self, request):
        cart = request.session.get('cart', {})
        return render(request, 'cart/cart.html', {'cart': cart})

class AddToCart(View):
    def post(self, request, product_id):
        cart = request.session.get('cart', {})
        cart[str(product_id)] = cart.get(str(product_id), 0) + 1
        request.session['cart'] = cart
        return redirect('cart')

class RemoveFromCart(View):
    def post(self, request, product_id):
        cart = request.session.get('cart', {})
        cart.pop(str(product_id), None)
        request.session['cart'] = cart
        return redirect('cart')