from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def show_product(request):
    # return render(request,'html_files\product.html')
    return render(request,'hmtl_files/product.html')

def show_cart(request):
    return render(request,'hmtl_files/cart.html')