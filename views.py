from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


# READ - show all students
def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})


# CREATE - add a new student
def add(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            register_no=request.POST['register_no'],
            department=request.POST['department'],
            course=request.POST['course'],
            email=request.POST['email'],
        )
        return redirect('home')
    return render(request, 'add.html')


# UPDATE - change a student using id
def update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.register_no = request.POST['register_no']
        student.department = request.POST['department']
        student.course = request.POST['course']
        student.email = request.POST['email']
        student.save()
        return redirect('home')
    return render(request, 'update.html', {'student': student})


# DELETE - remove a student using id
def delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('home')
