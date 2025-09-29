from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from .forms import CustomUserCreationForm
from django.contrib.auth import authenticate, login
from django.views import View


#CREATE YOUR VIEW HERE
def home(request):
    return render(request, "home.html")

@login_required  #pongo antes el req. de login si quiere ver los usuarios
def usuarios(request):
    return render(request, "usuarios.html")


class LogoutGetView(View):
    def get(self, request):
        logout(request)
        return redirect("login.html")  # o la página que quieras



def register(request):
    data = {
        'form': CustomUserCreationForm()
    }

    if request.method == 'POST':
        user_creation_form = CustomUserCreationForm(data=request.POST)

        if user_creation_form.is_valid():
            user_creation_form.save()

            user = authenticate(username=user_creation_form.cleaned_data['username'], password=user_creation_form.cleaned_data['password1'])
            login(request, user)
            return redirect('home')
        else:
            data['form'] = user_creation_form

    return render(request, "registration/register.html",data)