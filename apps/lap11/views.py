from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib import messages # For Task 5
from django.contrib.auth.decorators import login_required # For Task 3

# LIST
@login_required(login_url='login_view')
def student_list(request):
    students = Student.objects.all()
    return render(request, 'task1/list.html', {'students': students})

# ADD
@login_required(login_url='login_view')
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'task1/form.html', {'form': form})

# UPDATE
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'task1/form.html', {'form': form})

# DELETE
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'task1/delete_confirm.html', {'student': student})

from .models import Student2
from .forms import Student2Form

def student2_list(request):
    students = Student2.objects.all()
    return render(request, 'task2/list.html', {'students': students})

def student2_create(request):
    if request.method == 'POST':
        form = Student2Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student2_list')
    else:
        form = Student2Form()
    return render(request, 'task2/form.html', {'form': form})
from .models import Profile
from .forms import ProfileForm

def profile_create(request):
    if request.method == 'POST':
        # MUST include request.FILES to handle image data
        form = ProfileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('profile_list')
    else:
        form = ProfileForm()
    return render(request, 'task3/form.html', {'form': form})

def profile_list(request):
    profiles = Profile.objects.all()
    return render(request, 'task3/list.html', {'profiles': profiles})

# --- Task 1: Registration View ---
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Task 5: Add Success Message
            messages.success(request, 'You have successfully registered! Please login.')
            return redirect('login_view')
        else:
            # Task 5: Add Error Message if invalid
            messages.error(request, 'Registration failed. Please correct the errors.')
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})

# --- Task 2: Login View ---
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            # Log the user in
            user = form.get_user()
            login(request, user)
            # Task 5: Success Message
            messages.success(request, f'Welcome back, {user.username}! Login successfully.')
            # Redirect to the main student list from Lab 11
            if 'next' in request.POST:
                return redirect(request.POST.get('next'))
            return redirect('student_list') 
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})

# --- Task 4: Logout View ---
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login_view')

