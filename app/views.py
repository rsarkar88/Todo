from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib import auth
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from app.forms import TODOForm
from app.models import TODO
from django.contrib.auth.decorators import login_required


def home(request):
    if request.user.is_authenticated:
          user = request.user
          form = TODOForm()
          todos = TODO.objects.filter(user = user).order_by('priority')
          return render(request, 'index.html', context={'form' : form, 'todos' : todos})
    else:
        
          return render(request, 'index.html') 
#------------------------------------------------login-------------------------------------------------
def user_login(request):
    if request.method =="POST":
        username = request.POST['username']
        password = request.POST['password']

        if not User.objects.filter(username=username).first():
            messages.error(request, f"This {username} is not exist in our system !")
            return redirect("login")

        user = authenticate(request, username =username, password=password)

        if not user:
            messages.error(request, f"Invalid login credential!")
            return redirect("login")
        login(request, user)
        return redirect ("homepage")


    return render(request, "login.html")



#------------------------------------------------signup------------------------------------------------
def user_register(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        user_obj = User.objects.filter(username=username).first()
        if user_obj:
            messages.error(request, f"This {username} already exists!")
            return redirect("signup")

        user_obj = User.objects.filter(email=email).first()
        if user_obj:
            messages.error(request, f"This {email} already exists!")
            return redirect("signup")

        if password1 != password2:
            messages.error(request, "Password and confirm password are not the same!")
            return redirect("signup")

        user_obj = User(
            username=username,
            email=email
        )
        user_obj.set_password(password1)
        user_obj.save()
        messages.success(request, f"New user created with {email} and {username}!")
        return redirect("login")

    return render(request, "signup.html")


#------------------------------------------------Logout-----------------------------------------------
@login_required(login_url='login')
def user_logout(request):
    logout(request)
    return redirect("login")

#------------------------------------------------Todo-------------------------------------------------
@login_required(login_url='login')
def add_todo(request):
    if request.user.is_authenticated:
        user = request.user
        form = TODOForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            todo = form.save(commit=False)
            todo.user = user
            todo.save()
            print(todo)
            return redirect("homepage")
        else: 
            return render(request , 'index.html' , context={'form' : form})


@login_required(login_url='login')           
def delete_todo(request , id ):
    TODO.objects.get(pk = id).delete()
    return redirect('homepage')

@login_required(login_url='login')
def change_todo(request , id  , status):
    todo = TODO.objects.get(pk = id)
    todo.status = status
    todo.save()
    return redirect('homepage')


























