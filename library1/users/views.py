from django.shortcuts import render,redirect

from django.views import View
from .forms import SignupForm
from django.contrib.auth import authenticate, login, logout

from django.contrib import messages
from django.contrib.auth.models import User

from django.shortcuts import render, redirect
from django.views import View
from .forms import SignupForm, LoginForm

class Register(View):
    def get(self, request):
        form_instance = SignupForm()
        context = {'form': form_instance}
        return render(request, 'register.html', context)

    def post(self, request):
        form_instance = SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()

            return redirect('users:login')


        context = {'form': form_instance}
        return render(request, 'register.html', context)




class Loginuser(View):
    def get(self,request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request,'login.html',context)
    def post(self,request):
         form_instance=LoginForm(request.POST)
         if form_instance.is_valid():
              data=form_instance.cleaned_data #fetches data after validation
              u=data['username']  #retrieves username from cleaned data
              p=data['password']   #etrieves password from cleaned data
              user = authenticate(username=u, password=p)  # calls authenticate() to verify if user exists
                                                             #if record exists then it return user objects
                                                             #else none
              if user:
                  login(request, user)  # add the user into current session
                  return render(request,'home.html')
              else:
                  messages.error(request, "invalid credentials.")
                  return redirect('users:login')

from django.shortcuts import redirect

class Logoutuser(View):
    def get(self, request):
        logout(request)
        return redirect('users:login')

