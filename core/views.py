from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, "core/home.html")

def help_view(request):
    return render(request, "core/help.html")

@login_required
def profile_view(request):
    return render(request, "core/profile.html")

@login_required
def settings_view(request):
    return render(request, "core/settings.html")