from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
# def Home(request):
#     return HttpResponse("https://www.zepto.com/") # str
def Home(request):
    return render(request,"home.html")

def Contact(request):
    return render(request,"contact.html")

def About(request):
    return render(request,"about.html")