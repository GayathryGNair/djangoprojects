from django.shortcuts import render,redirect

from django.views import View
from .forms import SignupForm, LoginForm, SchoolForm, StudentForm
from django.contrib.auth import authenticate, login, logout

from django.contrib import messages

class Home(View):
    def get(self, request):
        return render(request, 'home.html')

class AdminHome(View):
    def get(self, request):
        return render(request, 'adminhome.html')

class StudentHome(View):
    def get(self, request):
        return render(request, 'studenthome.html')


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
                  return redirect('adminhome')
              elif user and user.is_superuser!=True:
                  login(request,user)
                  return redirect("studenthome")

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
        return render(request, 'addschool.html', context)



class Userlogout(View):
    def get(self,request):
        logout(request)
        return render(request, 'login.html')


class Addschool(View):
    def get(self, request):
        form_instance = SchoolForm()
        context = {'form': form_instance}
        return render(request, 'addschool.html', context)

    def post(self, request):
        form_instance = SchoolForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()

            return redirect('schoollist')


        context = {'form': form_instance}
        return render(request, 'register.html', context)

from app1.models import School
class Schoollist(View):
    def get(self,request):
        s=School.objects.all()
        context={'schools':s}
        return render(request,'schoollist.html',context)

class SchoolDetail(View):
    def get(self,request,i):
        s=School.objects.get(id=i)
        context={'school':s}
        return render(request,'schooldetail.html',context)



class StudentJoin(View):
    def get(self,request,i):
        form_instance=StudentForm()
        context={'form':form_instance}
        return render(request,'studentjoin.html',context)

    def post(self,request,i):
        s=School.objects.get(id=1) #selected school
        u=request.user             #current logged in user object
        form_instance=StudentForm(request.POST)
        if form_instance.is_valid():
            stu=form_instance.save(commit=False)
            stu.school=s #Assigns the selected school to student record
            stu.user=u     #Assign the current user to student record
            stu.save()     #saves the student record
            return redirect('schoollist')
