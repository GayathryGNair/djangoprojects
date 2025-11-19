from django.shortcuts import render, redirect
from django.views import View
from .forms import AddBookForm
from .models import Book

# Home Page
class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')


# Add Book Page
class AddBookView(View):
    def get(self, request):
        form = AddBookForm()
        return render(request, 'add_book.html', {'form': form})

    def post(self, request):
        form = AddBookForm(request.POST)
        if form.is_valid():
            Book.objects.create(
                title=form.cleaned_data['title'],
                author=form.cleaned_data['author'],
                price=form.cleaned_data['price'],
                pages=form.cleaned_data['pages'],
                language=form.cleaned_data['language']
            )
            return redirect('view_books')
        return render(request, 'add_book.html', {'form': form})


# View Books Page
class ViewBooksView(View):
    def get(self, request):
        books = Book.objects.all()
        return render(request, 'view_books.html', {'books': books})
