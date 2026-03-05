# apps/manufactures/forms.py

from django import forms
from .models import ManufacturingOrder
from apps.products.models import Product
from apps.boms.models import BillOfMaterials


class ManufacturingOrderForm(forms.ModelForm):
    class Meta:
        model = ManufacturingOrder
        fields = ['product', 'quantity']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Faqat BoM mavjud mahsulotlarni ko'rsatish
        self.fields['product'].queryset = Product.objects.filter(bom__isnull=False)

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity <= 0:
            raise forms.ValidationError('Miqdor 0 dan katta bo\'lishi kerak.')
        return quantity