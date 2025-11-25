from django import forms
from .models import Cliente

class DateInput(forms.DateInput):
    input_type = 'date'

class ClienteForm(forms.ModelForm):
    SEXO_CHOICES = (
        ('M', 'Masculino'),
        ('F', 'Femenino')
    )

    # Campos de User
    nombre = forms.CharField(label='Nombres', max_length=200)
    apellidos = forms.CharField(label='Apellidos', max_length=200)

    # Campo de sexo como dropdown
    sexo = forms.ChoiceField(label='Sexo', choices=SEXO_CHOICES, widget=forms.Select())

    class Meta:
        model = Cliente
        fields = ['dni', 'telefono', 'sexo', 'fecha_nacimiento']
        widgets = {
            'fecha_nacimiento': DateInput()
        }
