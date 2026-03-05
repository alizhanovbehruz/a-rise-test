# apps/manufactures/forms.py

from django import forms
from .models import BillOfMaterialItem, BillOfMaterials


class BillofMaterialsForm(forms.ModelForm):
    class Meta:
        model = BillOfMaterials
        fields = ['product']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select-mrp'}),
        }
    

class BillOfMaterialItemForm(forms.ModelForm):
    class Meta:
        model = BillOfMaterialItem
        fields = ['component', 'quantity']
        widgets = {
            'component': forms.Select(attrs={'class': 'form-select-mrp'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control-mrp', 'min': 0}),
        }


BomItemFormSet = forms.inlineformset_factory(
    parent_model=BillOfMaterials,     
    model=BillOfMaterialItem,         
    form=BillOfMaterialItemForm, 
    extra=1,
    can_delete=True,
)