from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def contact(request):
    msg= "welcome to contact page"
    return HttpResponse("This is the contact page.")
