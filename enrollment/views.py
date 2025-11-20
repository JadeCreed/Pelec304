from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import StudentForm,ParentForm,SubjectForm,SchoolForm
from .models import Student,Parent,Subject,School

@login_required
def student_form_view(request):
    # Only get existing student for this user
    student = Student.objects.filter(user=request.user).order_by('-id').first()

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            student_instance = form.save(commit=False)
            student_instance.user = request.user
            student_instance.save()
            return redirect('parent_form')
    else:
        # pre-fill form if student exists, otherwise empty form
        form = StudentForm(instance=student)

    return render(request, 'enrollment/student_form.html', {'form': form})


@login_required
def parent_form_view(request):
    student = Student.objects.filter(user=request.user).order_by('-id').first()
    if not student:
        return redirect('student_form')

    parent = Parent.objects.filter(user=request.user, student=student).order_by('-id').first()

    if request.method == "POST":
        if parent:
            form = ParentForm(request.POST, instance=parent)
        else:
            form = ParentForm(request.POST)

        if form.is_valid():
            parent_instance = form.save(commit=False)
            parent_instance.user = request.user
            parent_instance.student = student
            parent_instance.save()
            return redirect('subject_form')
    else:
        if parent:
            form = ParentForm(instance=parent)
        else:
            form = ParentForm()

    return render(request, 'enrollment/parent_form.html', {'form': form})

@login_required
def subject_form_view(request):
    student = Student.objects.filter(user=request.user).order_by('-id').first()
    if not student:
        return redirect('student_form')

    parent = Parent.objects.filter(user=request.user, student=student).order_by('-id').first()
    if not parent:
        return redirect('parent_form')

    subject = Subject.objects.filter(user=request.user, student=student).order_by('-id').first()

    if request.method == "POST":
        if subject:
            form = SubjectForm(request.POST, instance=subject)
        else:
            form = SubjectForm(request.POST)

        if form.is_valid():
            subject_instance = form.save(commit=False)
            subject_instance.user = request.user
            subject_instance.student = student
            subject_instance.save()
            return redirect('school_form')
    else:
        if subject:
            form = SubjectForm(instance=subject)
        else:
            form = SubjectForm()

    return render(request, 'enrollment/subject_form.html', {'form': form})

@login_required
def school_form_view(request):
    student = Student.objects.filter(user=request.user).order_by('-id').first()
    if not student:
        return redirect('student_form')

    parent = Parent.objects.filter(user=request.user, student=student).order_by('-id').first()
    if not parent:
        return redirect('parent_form')

    subject = Subject.objects.filter(user=request.user, student=student).order_by('-id').first()
    if not subject:
        return redirect('subject_form')

    school = School.objects.filter(user=request.user, student=student).order_by('-id').first()

    if request.method == "POST":
        if school:
            form = SchoolForm(request.POST, instance=school)
        else:
            form = SchoolForm(request.POST)

        if form.is_valid():
            school_instance = form.save(commit=False)
            school_instance.user = request.user
            school_instance.student = student
            school_instance.save()
            return redirect('dashboard')  # Next step: Dashboard
    else:
        if school:
            form = SchoolForm(instance=school)
        else:
            form = SchoolForm()

    return render(request, 'enrollment/school_form.html', {'form': form})

@login_required
def dashboard_view(request):
    # Fetch the student linked to the logged-in user
    student = get_object_or_404(Student, user=request.user)
    
    context = {
        'student': student
    }
    return render(request, 'enrollment/dashboard.html', context)
