from django import forms

class AddBookForm(forms.Form):
    title = forms.CharField(label="Book Title", max_length=100)
    author = forms.CharField(label="Author", max_length=100)
    price = forms.IntegerField(label="Price")
    pages = forms.IntegerField(label="Pages")
    language = forms.CharField(label="Language", max_length=50)

