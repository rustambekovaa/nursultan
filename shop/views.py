from django.shortcuts import render

from .models import Clothes

def home(request):
    clothes = Clothes.objects.all()
    
    return render(request, 'home.html',{
        'clothes':clothes
    })



def detail(request):
    clothes = Clothes.objects.all()
    return render(request, 'detail.html',{
        'clothes':clothes
    })

