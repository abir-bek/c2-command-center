from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm

from django.utils import timezone

from .models import LoginLog  
def landing_view(request):
    if request.user.is_authenticated:
        return redirect('welcome')
    return render(request, 'landing.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('welcome') 

    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                LoginLog.objects.create(user=user)
                messages.success(request, f"Bienvenue, {user.username} !")
                return redirect('welcome')
            else:
                messages.error(request, "Erreur d'authentification. Veuillez réessayer.")
        else:
            messages.error(request, "Mot de passe ou nom d'utilisateur incorrect. Veuillez réessayer.")
    else:
        form = AuthenticationForm()

    return render(request, 'authenticate/login.html', {'form': form})

def logout_view(request):

    log = LoginLog.objects.filter(
        user=request.user,
        logout_time__isnull=True
    ).last()

    if log:
        log.logout_time = timezone.now()
        log.save()

    logout(request)
    messages.success(request, "Vous avez été déconnecté avec succès.")
    return redirect('login')