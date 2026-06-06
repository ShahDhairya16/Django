from django.shortcuts import render
from .models import Music

def home (request):
    return render(request, 'home.html')

def music_list(request):
    name = request.GET.get('name')
    if name:
        music = Music.objects.filter(name__icontains=name)
    else:
        music = Music.objects.all()
    return render(request, 'music_list.html', {'music': music})
# Create your views here.
