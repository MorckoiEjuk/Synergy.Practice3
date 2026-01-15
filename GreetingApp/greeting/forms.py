from django import forms
from .models import UserName

class NameForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Введите ваше имя',
            'autofocus': True,
            'required': True
        })

    class Meta:
        model = UserName
        fields = ['name']
        labels = {'name': ''}
