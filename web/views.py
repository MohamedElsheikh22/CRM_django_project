from django.shortcuts import render, redirect, get_object_or_404
from .models import Record
from .forms import CreateUserForm, LoginForm, CreateRecordForm, UpdateRecord
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
# Create your views here.

def home(request):
    return render(request, 'pages/home.html')

@login_required(login_url='login')
def dashboard(request):
    records = Record.objects.all()
    query = request.GET.get('query')
    if query:
        records = Record.objects.filter(
            Q(firstname__icontains=query)|
            Q(lastname__icontains=query)|
            Q(phone__icontains=query)
        )

    context = {
        'records': records,
        'query': query

    }
    return render(request, 'pages/dashboard.html', context)

def register(request):
    form = CreateUserForm()
    if request.method == 'POST':
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully')
            return redirect('login')
    context = {
        'form': form
    }
    
    return render(request, 'pages/register.html', context)

def my_login(request):
    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'Logged in successfully')
            return redirect('dashboard')
    context = {
        'form': form
    }
    return render(request, 'pages/login.html', context)

def my_logout(request):
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('login')

@login_required(login_url='login')
def create_record(request):
    form = CreateRecordForm()
    if request.method == 'POST':
        form = CreateRecordForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Recored created successfully')
            return redirect('dashboard')
    context = {
        'form': form
    }
    return render(request, 'pages/create.html', context)

@login_required(login_url='login')
def view_record(request, pk):
    record = get_object_or_404(Record, id=pk)
    context = {
        'record': record
    }
    return render(request, 'pages/view.html', context)

@login_required(login_url='login')
def update_record(request, pk):
    record = get_object_or_404(Record, id=pk)
    form = UpdateRecord(instance=record)
    if request.method == 'POST':
        form = UpdateRecord(request.POST, instance=record)
        if form.is_valid():
            form.save()
            messages.success(request, 'Recored updated successfully')
            return redirect('dashboard')
    context = {
        'form': form,
        'record': record
    }
    return render(request, 'pages/update.html', context)

@login_required(login_url='login')
def delete_record(request, pk):
    record = get_object_or_404(Record, id=pk)
    record.delete()
    messages.success(request, 'Recored deleted successfully')
    return redirect('dashboard')

