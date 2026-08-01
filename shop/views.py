from django.shortcuts import render, redirect, get_object_or_404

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




def cloth_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')

        Clothes.objects.create(
                        title=title,
                        description=description
                )
        return redirect('home')
    return render(request, 'cloth_create.html')

def cloth_update(request,id):
    cloth = get_object_or_404(Clothes,id = id)
    if request.method == 'POST':
        cloth.title = request.POST.get('title')
        cloth.description = request.POST.get('description')
        cloth.save()
        return redirect('home')
    return render(request, 'cloth_update.html',{
        'cloth': cloth
    })


def cloth_delete(request, id):
    cloth = get_object_or_404(Clothes, id = id)

    if request.method == 'POST':
        cloth.delete()
        return redirect('home')
    return render(request, 'cloth_delte.html',{
        'cloth':cloth
    })



    



def detail(request):
    clothes = Clothes.objects.all()
    return render(request, 'detail.html',{
        'clothes':clothes
    })

