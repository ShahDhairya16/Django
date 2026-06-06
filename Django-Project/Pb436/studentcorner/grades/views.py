from django.shortcuts import render
from .models import Marksheet

# Create your views here.

def home (request):
    return render(request,'home.html')\

def grades_list(request):
    name = request.GET.get('q')

    if(name):
        grade_list = Marksheet.objects.filter(student_name__icontains = name)
    else:
        grade_list = Marksheet.objects.all()

    # grade = {'Name':grade_list.student_name,'Roll No':grade_list.roll_no,'Semester':grade_list.semester,'Date':grade_list.date,'SPI':grade_list.spi}
    return render(request,'grades.html',{'grades':grade_list})
