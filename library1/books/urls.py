from django.urls import path
from .views import HomeView, AddBookView, ViewBooksView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('add/', AddBookView.as_view(), name='add_book'),
    path('view/', ViewBooksView.as_view(), name='view_books'),
]
