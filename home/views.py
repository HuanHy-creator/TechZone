from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from.models import Product
# Create your views here.

def index(request):
    return render(request, "home.html ")
def product(request):
    products = Product.object.all()

    context = {
        'product_list': product,
    }
    return render(request, "product.html ", context) 

def detail(request, id):
    product = get_object_or_404(Product, pk=id)
    context = {
        'product': product
    }
    return render(request, 'detail.html', context)