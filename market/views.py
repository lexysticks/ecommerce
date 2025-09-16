
from django.shortcuts import render
from .models import Product

def productview(request):
    products = Product.objects.all()  # better variable name
    context = {
        'products': products
    }
    return render(request, 'market/home.html', context)
