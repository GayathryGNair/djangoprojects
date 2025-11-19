"""
URL configuration for library project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path

from books import views
app_name="Books"
urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('add-book/', views.AddBookView.as_view(), name='add_book'),
    path('view-books/', views.ViewBooks.as_view(), name='view_books'),
    path('detail/<int:i>', views.Detailview.as_view(), name='detail'),
    path('delete/<int:i>',views.Deleteview.as_view(), name='delete'),
    path('edit/<int:i>',views.Editview.as_view(), name='edit'),
]
