# apps/manufactures/forms.py

from django import forms
from apps.products.models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name','description','stock','unit']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control-mrp'}),
            'description': forms.Textarea(attrs={'class': 'form-control-mrp', 'rows': 4}),
            'stock': forms.NumberInput(attrs={'class': 'form-control-mrp', 'min': 0}),
            'unit': forms.Select(attrs={'class': 'form-select-mrp'}),
        }