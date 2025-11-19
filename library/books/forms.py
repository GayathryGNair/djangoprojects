from django import forms

# class AddBookForm(forms.Form):
#     title = forms.CharField()
#     author = forms.CharField()
#     price = forms.IntegerField()
#     pages = forms.IntegerField()
#     language = forms.CharField()

from books.models import Book

class AddBookForm(forms.ModelForm): #defines the form based on Book model
    class Meta:   #inner class used to define structure of forms
        model=Book
        fields="__all__"
