from django.shortcuts import render
from .models import Student

def home(request):
    query = request.GET.get('q')
    if query:
        students = Student.objects.filter(name__icontains=query)
    else:
        students = Student.objects.all()
    return render(request, 'home.html',{'students': students})


def welcome(request):
    return render(request, 'welcome.html')

def studinfo(request, stuid):
    student = Student.objects.get(stuid=stuid)
    return render(request, 'studinfo.html', {'student': student})

def student_search(request):
    query = request.GET.get('q')
    if query:
        students = Student.objects.filter(name__icontains=query)
    else:
        students = Student.objects.all()
    return render(request, 'home.html', {'students': students, 'query': query})
# Create your views here.
