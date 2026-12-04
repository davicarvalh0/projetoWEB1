from django.http import HttpResponse
from django.template import loader
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm


def index(request):

    template = loader.get_template('index.html')
    return HttpResponse(template.render({}, request))

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, 'Login realizado com sucesso')
            return redirect('contas:index')
    else:
        form = AuthenticationForm(request)

    template = loader.get_template('contas/login.html')
    return HttpResponse(template.render({'form': form}, request))

def user_logout(request):
    logout(request)
    messages.success(request, 'Você deslogou do sistema')
    return redirect('contas:login')