from django import forms
from .views import Materias,Professor
#FORMULARIO PARA CREAR MATERIAS
class Create_Newmateria(forms.ModelForm):
    class Meta:
        model = Materias
        fields = ['tittle', 'description']
        widgets = {
            'tittle': forms.TextInput(attrs={'class': 'form-control', 'placeholder':'Write a tittle'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder':'Write a description'}),
        }


#FORMULARIO PARA REGISTRAR MAESTROS

class Create_NewProfesor(forms.Form):
    name = forms.CharField(label='Nombre del profesor',max_length=80,widget=forms.TextInput(attrs={'class' : 'input'}))
    username = forms.CharField(label='Nombre de usuario',max_length=25,widget=forms.TextInput(attrs={'class' : 'input'}))
    correo = forms.CharField(label='Correo Electronico',max_length=50,widget=forms.TextInput(attrs={'class' : 'input'}))
    celular =  forms.CharField(label='Numero de telefono',max_length=12,widget=forms.TextInput(attrs={'class' : 'input'}))
    password = forms.CharField(label='Contraseña',max_length=16,widget=forms.TextInput(attrs={'class' : 'input'}))
    materia = forms.ModelChoiceField(
        queryset=Materias.objects.all(),
        label='Materia',
        widget=forms.Select(attrs={'class': 'input'})
    )

#FORMULARIO COMPATIBLE CON INSTANCE PARA PODER HACER UN UPDATE
class Create_Newmateriaisntance(forms.ModelForm):
    class Meta:
        model = Materias
        fields = ['tittle', 'description']
        widgets = {
            'tittle': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
        }
        labels = {
            'tittle': 'Titulo de la materia',
            'description': 'Descripcion de la materia',
        }


class Create_NewProfesorisntace(forms.ModelForm):
    class Meta:
        model = Professor
        fields = ['name', 'username', 'correo', 'celular', 'password', 'materia']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'input'}),
            'username': forms.TextInput(attrs={'class': 'input'}),
            'correo': forms.TextInput(attrs={'class': 'input'}),
            'celular': forms.TextInput(attrs={'class': 'input'}),
            'password': forms.TextInput(attrs={'class': 'input'}),
            'materia': forms.Select(attrs={'class': 'input'}),
        }
        labels = {
            'name': 'Nombre del profesor',
            'username': 'Nombre de usuario',
            'correo': 'Correo Electrónico',
            'celular': 'Número de teléfono',
            'password': 'Contraseña',
            'materia': 'Materia',
        }

