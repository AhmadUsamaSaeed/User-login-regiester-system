from django.shortcuts import render, HttpResponse
from django.contrib.auth import logout, login , authenticate
from django.shortcuts import redirect
from django.contrib.auth.models import User


# Create your views here.
def homePage(request):
    return render(request, 'home.html')

def loginPage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password1 = request.POST.get('password')
        user=authenticate(request, username = username, password = password1)
        if user is not None:
            login(request, user)
            return redirect ('homePage')
        else:
            return HttpResponse ('Username and password is incorrect !!!')
    return render(request, 'login.html')


def signupPage(request):
    if request.method == "POST":
        uname = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        my_user = User.objects.create_user(uname, email, password1)
        my_user.save()
        # return HttpResponse ("user is working")
        return redirect('loginPage')
    return render (request, 'signup.html')

def logout_user(request):
    logout(request)
    return redirect('loginPage')