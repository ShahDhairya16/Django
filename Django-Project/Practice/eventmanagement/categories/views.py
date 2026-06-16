from django.shortcuts import render
from .models import Category

def categories(request):
    data = Category.objects.all()
    return render(request,'categories.html',{'categories':data})
# Create your views here.
