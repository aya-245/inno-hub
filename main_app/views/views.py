from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from ..models import CustomUser


def home(request):
    return render(request, 'home.html')

@login_required
def dashboard(request):
    if request.user.role == CustomUser.Roles.ADMIN:
        return redirect('/dashboard/admin/')
    if request.user.role == CustomUser.Roles.COMPADMIN:
        return redirect('/dashboard/compAdmin/')
    if request.user.role == CustomUser.Roles.JUDGE:
        return redirect('/dashboard/judge/')
    if request.user.role == CustomUser.Roles.PARTICIPANT:
        return redirect('/dashboard/participant/')