from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.models import User
from django.contrib.auth import login

class UserProfile(View):
    def get(self, request):
        return render(request, 'users/profile.html', {'user': request.user})

class RegisterView(View):
    def get(self, request):
        return render(request, 'users/register.html')

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(username=username, password=password, email=email)
            login(request, user)
            return redirect('home')
        return render(request, 'users/register.html', {'error': 'Utilisateur déjà existant'})