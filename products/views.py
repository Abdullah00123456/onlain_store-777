from django.shortcuts import render, get_object_or_404
from .models import Product

def index(request):
    products = Product.objects.all()
    return render(request, '/index.html', {'': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, '/product_detail.html', {'': product})

def man_products(request):
    products = Product.objects.filter(category__title__iexact='Мужская')
    return render(request, '/man.html', {'': products})

def woman_products(request):
    products = Product.objects.filter(category__title__iexact='Женская')
    return render(request, '/woman.html', {'': products})

def contacts(request):
    return render(request, '/contacts.html')
