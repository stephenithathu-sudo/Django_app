from urllib import request

from django.shortcuts import render, redirect
from django.http import HttpResponse 
from .models import Profile,Project
from rest_framework import viewsets
from . import serializers
from django.contrib.auth import authenticate, login as auth_login,logout as auth_logout
from django.contrib.auth.models import User
from .forms import Sign_upForm, LoginForm




class Profileview(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = serializers.ProfileSerializer

    
class Projectview(viewsets.ModelViewSet):
        queryset = Project.objects.all()
        serializer_class = serializers.ProjectSerializer


def portfolio(request):
    gns3_project = Project.objects.order_by('-id').first()
    return render(request, 'index.html', {'gns3_project': gns3_project})
# login view
def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            # Find user by email and authenticate with username
            try:
                user_obj = User.objects.get(email=email)
                user = authenticate(request, username=user_obj.username, password=password)
                if user is not None:
                    auth_login(request, user)
                    return redirect('index.html')  # Redirect to portfolio page on successful login
                else:
                    form.add_error(None, 'Invalid email or password')
                    return render(request, 'login.html', {'form': form})
            except User.DoesNotExist:
                form.add_error(None, 'Invalid email or password')
                return render(request, 'login.html', {'form': form})
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})
# sign_up view
def sign_up(request):
    if request.method == 'POST':
        form = Sign_upForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            if User.objects.filter(email=email).exists():
                form.add_error('email', 'Email already used')
                return render(request, 'sign_up.html', {'form': form})
            if User.objects.filter(username=username).exists():
                form.add_error('username', 'Username already exists')
                return render(request, 'sign_up.html', {'form': form})
            user = User.objects.create_user(username=username, email=email, password=password)
            auth_login(request, user)
            return redirect('login')  # Redirect to login page after successful sign-up
        else:
            return render(request, 'sign_up.html', {'form': form})
    else:
        form = Sign_upForm()
    return render(request, 'sign_up.html', {'form': form})
