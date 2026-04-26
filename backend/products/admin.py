from django.contrib import admin
from .models import Category,Produit

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
      prepopulated_fields={'slug':('name',)}

@admin.register(Produit)
class ProductAdmin(admin.ModelAdmin):
      list_display=('name','category','price','stock')
      list_filter=('category',)
      search_fields=('name','description')
