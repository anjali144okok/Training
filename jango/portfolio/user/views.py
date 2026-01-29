from django.shortcuts import render

# Create your views here.
def profile(request):
    return render(request, "profile.html")
def skill(request):
    return render(request, "skill.html")
def project(request):
    return render(request, "project.html")
def home(request):
    info={'name':"Anjali",'age':23, 'gender':'m' }
    return render(request, "home.html",{'info':info})
