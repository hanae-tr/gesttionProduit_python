from django.shortcuts import render
from django.views import View
from .data import products

# Create your views here.

class ProductsListe(View):
    def get(self,request):
        return render(request,'products/products_list.html',{'products':products})
    
        '''
class ProductsListView(ListView):
    model=products
    template_name='products/products_list.html'
    context_object_name='produits'''