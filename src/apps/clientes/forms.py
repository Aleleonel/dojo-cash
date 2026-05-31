from django import forms

from .models import Cliente


class ClienteForm(forms.ModelForm):

    class Meta:

        model = Cliente

        fields = (
            'nome',
            'cpf',
            'telefone',
            'email',
            'data_aniversario',
        )

        widgets = {

            'nome': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'cpf': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'telefone': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),

            'data_aniversario': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }