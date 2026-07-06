from django.shortcuts import render

from .models import Student


from django.contrib.auth.decorators import login_required
from django.db.models import Q
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import StudentSerializer
from rest_framework import status

@api_view(['GET','POST'])
def student_api(request):
    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many = True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = StudentSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = 201)
        else:
            return Response(serializer.errors, status = 400)

@api_view(['GET','PUT','DELETE'])
def student_detail_api(request, id):
    student = Student.objects.get(id = id)
    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = StudentSerializer(student, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status = 400)
    elif request.method == 'DELETE':
        student.delete()
        return Response(status = 204)
    

@login_required
def student_list(request):

    search = request.GET.get("search")

    if search:

        students = Student.objects.filter(

            Q(name__icontains=search) |

            Q(department__icontains=search) |

            Q(city__icontains=search)

        )

    else:

        students = Student.objects.all()

    return render(
        request,
        "students/list.html",
        {"students": students, 'search':search}
    )

from django.shortcuts import redirect


@login_required
def add_student(request):

    if request.method == "POST":

        Student.objects.create(

            name=request.POST["name"],

            email=request.POST["email"],

            phone=request.POST["phone"],

            department=request.POST["department"],

            semester=request.POST["semester"],

            cgpa=request.POST["cgpa"],

            city=request.POST["city"]
        )

        return redirect("student_list")

    return render(

        request,

        "students/add.html"
    )

from django.shortcuts import get_object_or_404

@login_required
def edit_student(request, id):

    student = get_object_or_404(
        Student,
        id=id
    )

    if request.method == "POST":

        student.name = request.POST["name"]

        student.email = request.POST["email"]

        student.phone = request.POST["phone"]

        student.department = request.POST["department"]

        student.semester = request.POST["semester"]

        student.cgpa = request.POST["cgpa"]

        student.city = request.POST["city"]

        student.save()

        return redirect(
            "student_list"
        )

    return render(

        request,

        "students/edit.html",

        {"student": student}
    )

@login_required
def student_details(request, id):

    student = get_object_or_404(
        Student,
        id=id
    )

    return render(
        request,
        "students/details.html",
        {"student": student}
    )

@login_required
def delete_student(request, id):

    student = get_object_or_404(
        Student,
        id=id
    )

    if request.method == "POST":

        student.delete()

        return redirect(
            "student_list"
        )

    return render(
        request,
        "students/delete.html",
        {"student": student}
    )