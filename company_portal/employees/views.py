from django.views import View
from django.shortcuts import render, redirect
from .forms import EmployeeForm

class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')


class AddView(View):
    def get(self, request):
        form_instance = EmployeeForm()
        context = {'form': form_instance}
        return render(request, 'add_employee.html', context)

    def post(self, request):
        form_instance = EmployeeForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            context = {'form': form_instance}
            return render(request, 'home.html', context)


