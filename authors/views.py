from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render

from .forms import AuthenticationFormUser


def login_view(request):
    if request.POST:
        form = AuthenticationFormUser(request.POST)
        username = request.POST['username']
        password = request.POST['password']

        print(form)
        print(username)

        user = authenticate(
            request, username=username, password=password
        )

        if user is not None:
            login(request, user)

            return redirect('staff:list_all_sessions')

    else:
        form = AuthenticationFormUser()

    return render(request, 'login.html', context={'form': form})


def logout_view(request):
    logout(request)

    return redirect('authors:login')
