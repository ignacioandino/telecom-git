from django import forms
from .models import Producto

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['codigo', 'nombre', 'precio', 'stock']
        widgets = {
            'codigo': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ingrese el código'
            }),
            'nombre': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ingrese el nombre'
            }),
            'precio': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'stock': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': '0'
            }),
        }
        labels = {
            'codigo': 'Código',
            'nombre': 'Nombre',
            'precio': 'Precio',
            'stock': 'Stock',
        }