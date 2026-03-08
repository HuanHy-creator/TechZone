from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse

from .forms import ContactForm
from .models import Product
# Create your views here.

def index(request):
    return render(request, "home.html ")
def product(request):
    products = Product.objects.all()

    context = {
        'product_list': products,
    }
    return render(request, "product.html ", context) 

def detail(request, id):

    product = get_object_or_404(Product, pk=id)
    context = {
        'product': product
    }
    return render(request, 'detail.html', context)
def contact(request):
    if request.method ==  "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            print(f"Nhận được liên hệ từ: {data['email']}")
            print(f"Nội dung: {data['content']}")

            return HttpResponse("Cảm ơn! Chúng tôi đã nhận được phản hồi của bạn")
    else:
        form = ContactForm()
        
    return render(request, 'contact.html', {'form': form})