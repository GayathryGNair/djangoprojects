from django.shortcuts import render,redirect

from django.views import View
from .forms import SignupForm, LoginForm
from django.contrib.auth import authenticate, login, logout

from django.contrib import messages

class Home(View):
    def get(self, request):
        return render(request, 'home.html')

class AdminHome(View):
    def get(self, request):
        return render(request, 'Adminhome.html')

class StudentHome(View):
    def get(self, request):
        return render(request, 'studenthome.html')

class TeacherHome(View):
    def get(self, request):
        return render(request, 'teacherhome.html')
class Userlogin(View):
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
              if user and user.is_superuser==True:

                  login(request, user)  # add the user into current session
                  return render(request,'home.html')
              elif user and user.role=="student":
                  login(request,user)
                  return redirect("studenthome")
              elif user and user.role=="teacher":
                  login(request,user)
                  return redirect("teacherhome")
              else:
                  messages.error(request, "invalid credentials.")
                  return redirect('login')





class Register(View):
    def get(self, request):
        form_instance = SignupForm()
        context = {'form': form_instance}
        return render(request, 'register.html', context)

    def post(self, request):
        form_instance = SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()

            return redirect('login')


        context = {'form': form_instance}
        return render(request, 'register.html', context)



class Userlogout(View):
    def get(self,request):
        logout(request)
        return render(request, 'login.html')