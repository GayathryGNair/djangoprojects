from django.shortcuts import render,redirect

from django.views import View
from .forms import SignupForm
from django.contrib.auth import authenticate, login, logout


class Register(View):
    def get(self, request):
        form_instance = SignupForm()
        context = {'form': form_instance}
        return render(request, 'register.html', context)

    def post(self, request):
        form_instance = SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect( 'login')

class Loginuser(View):
    def get(self,request):
        return render(request,'login.html')

class Logoutuser(View):
    def get(self,request):
        return render(request,'login.html')