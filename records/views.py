from django.shortcuts import render, redirect, get_object_or_404
from .forms import AddStudentForm, SearchForm
from .models import Student, create_block_for_student, Block
from django.contrib import messages

def index(request):
    add_form = AddStudentForm(request.POST or None)
    search_form = SearchForm(request.POST or None)
    student = None
    if request.method == 'POST' and 'add_student' in request.POST:
        if add_form.is_valid():
            cd = add_form.cleaned_data
            student, created = Student.objects.get_or_create(student_id=cd['student_id'], defaults={
                'name': cd['name'], 'department': cd['department'], 'grade': cd['grade']
            })
            if not created:
                # update details but still append new block to ledger
                student.name = cd['name']
                student.department = cd['department']
                student.grade = cd['grade']
                student.save()
            create_block_for_student(student)
            messages.success(request, 'Student record added to ledger.')
            return redirect('records:index')
    if request.method == 'POST' and 'search' in request.POST:
        if search_form.is_valid():
            sid = search_form.cleaned_data['student_id']
            try:
                return redirect('records:view_student', student_id=sid)
            except:
                messages.error(request, 'Student not found.')
    return render(request, 'records/index.html', {'add_form': add_form, 'search_form': search_form})

def view_student(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)
    blocks = Block.objects.filter(student=student).order_by('index')
    return render(request, 'records/student.html', {'student': student, 'blocks': blocks})
