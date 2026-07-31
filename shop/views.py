from django.shortcuts import render, redirect

from .models import Clothes

def home(request):
    query = request.GET.get('q')
    if query:
        clothes = Clothes.objects.filter(title__icontains = query, is_active = True)
    else:
        clothes = Clothes.objects.all()

    return render(request, 'home.html',{
        'clothes':clothes,
    })


def  cloth_create(request):
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')

        Clothes.objects.create(
            title = title,
            description = description,

        )
        return redirect('home')

    return render(request, 'cloth_create.html')


def detail(request):
    clothes = Clothes.objects.all()
    return render(request, 'detail.html',{
        'clothes':clothes
    })

