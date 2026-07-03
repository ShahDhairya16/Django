from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def home(request):
    query = request.GET.get('q')
    students = Student.objects.filter(name__icontains=query) if query else Student.objects.all()
    return render(request, 'home.html', {'students': students})

def welcome(request):
    return render(request, 'welcome.html')

def studinfo(request, stuid):
    student = get_object_or_404(Student, stuid=stuid)
    return render(request, 'studinfo.html', {'student': student})

def student_search(request):
    query = request.GET.get('q')
    students = Student.objects.filter(name__icontains=query) if query else Student.objects.all()
    return render(request, 'home.html', {'students': students, 'query': query})

def student_create(request):
    if request.method == 'POST':
        Student.objects.create(
            ID=request.POST['ID'],
            stuid=request.POST['stuid'],
            name=request.POST['name'],
            email=request.POST['email'],
            result=request.POST['result'],
        )
        return redirect('home')
    return render(request, 'student_form.html', {'action': 'Add'})

def student_update(request, stuid):
    student = get_object_or_404(Student, stuid=stuid)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.result = request.POST['result']
        student.save()
        return redirect('home')
    return render(request, 'student_form.html', {'action': 'Update', 'student': student})

def student_delete(request, stuid):
    student = get_object_or_404(Student, stuid=stuid)
    if request.method == 'POST':
        student.delete()
        return redirect('home')
    return render(request, 'student_confirm_delete.html', {'student': student})
