from django.shortcuts import render, redirect
from .models import Feature
from django.contrib.auth.models import User

def index(request):
    features = Feature.objects.all()
    return render(request, 'index.html', {'features': features})

def counter(request):
    text = request.POST['text']
    amount_of_words = len(text.split())
    return render(request, 'counter.html', {'amount': amount_of_words})

def register(request):
    if request.method == 'POST':
        u = request.POST['username']
        p = request.POST['password']
        user = User.objects.create_user(username=u, password=p)
        user.save()
        return redirect('/')
    return render(request, 'register.html') 