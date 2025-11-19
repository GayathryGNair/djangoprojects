from django.shortcuts import render, redirect,get_object_or_404

from django.views import View
from .forms import AddBookForm
from books.models import Book



class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')


class AddBookView(View):
    def get(self, request):
        form_instance = AddBookForm()
        context = {'form': form_instance}
        return render(request, 'add_book.html', context)

    def post(self, request):
        form_instance = AddBookForm(request.POST,request.FILES)
        if form_instance.is_valid():
            # data = form_instance.cleaned_data
            # t=data['title']
            # a=data['author']
            # p=data['price']
            # pg=data['pages']
            # l=data['language']
            # b=Book.objects.create(title=t,author=a,price=p,pages=pg,language=l)
            # b.save()
            form_instance.save()

            return redirect('add_book')
        # If invalid, re-render the form with errors
        context = {'form': form_instance}
        return render(request, 'add_book.html', context)


class ViewBooks(View):
    def get(self,request):
        b=Book.objects.all()
        context={'books': b}
        return render(request,'view_books.html',context)

class Detailview(View):
    def get(self,request,i):
        b=Book.objects.get(id=i)
        context={'book':b}
        return render(request,'detail.html',context)

class Deleteview(View):
    def get(self, request, i):
        book = get_object_or_404(Book, id=i)
        book.delete()
        return redirect('view_books')

class Editview(View):
    def get(self,request,i):
        b=Book.objects.get(id=i)
        form_instance=AddBookForm(instance=b)
        context={'form':form_instance}
        return render(request,'edit.html',context)

    def post(self, request,i):
        b=Book.objects.get(id=i)
        form_instance = AddBookForm(request.POST, request.FILES,instance=b)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('add_book')