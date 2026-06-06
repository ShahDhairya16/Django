from django.shortcuts import render
from .models import Student

def home(request):
    return render(request,'home.html');

def student_list(request):
    name = request.GET.get('q')
    if name:
        students = Student.objects.filter(name__icontains=name)
    else:
        students = Student.objects.all()
    return render(request,'student.html',{'students':students})


