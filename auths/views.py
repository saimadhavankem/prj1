from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def register(request):
    return HttpResponse('<h1 style="color: purple;background-color: red;text-align:center;">Registration Form (First Fill Chey)</h1>')

def login(request):
    return HttpResponse('<h1 style="color: red;background-color: green;text-align:center;">Login Form (register Aithe Ikkadeke Raa)</h1>')