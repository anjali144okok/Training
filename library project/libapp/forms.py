from .models import book
from django import forms

class bookForm(forms.ModelForm):
    class Meta:
        model = book
        fields = '__all__'