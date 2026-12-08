from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


def home(request):
    """Home page (Task 2)."""
    return render(request, 'students/home.html')


def add_student(request):
    """CREATE (Task 4): show the form, and save data when submitted."""
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'].strip(),
            subject=request.POST['subject'].strip(),
            batch_time=request.POST['batch_time'].strip(),
            phone=request.POST['phone'].strip(),
        )
        return redirect('student_list')
    return render(request, 'students/add_student.html')


def student_list(request):
    """READ (Task 5): get all students and show them in a table."""
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})


def edit_student(request, id):
    """UPDATE (Task 6): form pre-filled with the student's current data."""
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST['name'].strip()
        student.subject = request.POST['subject'].strip()
        student.batch_time = request.POST['batch_time'].strip()
        student.phone = request.POST['phone'].strip()
        student.save()
        return redirect('student_list')
    return render(request, 'students/edit_student.html', {'student': student})


def delete_student(request, id):
    """DELETE (Task 7): remove the record, then go back to the list."""
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')
