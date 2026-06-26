from django import forms
from . import models

class EntryForm(forms.ModelForm):
    class Meta:
        model = models.Entry
        fields = "__all__"
