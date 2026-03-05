from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView

from apps.products.models import Product
from .models import BillOfMaterials, BillOfMaterialItem
from .forms import BillofMaterialsForm, BillOfMaterialItemForm, BomItemFormSet
from django.contrib import messages


class BomListView(ListView):
    model = BillOfMaterials
    template_name = 'bom/bom_list.html'
    context_object_name = 'boms'

    def get_queryset(self):
        return BillOfMaterials.objects.select_related('product').prefetch_related('items__component')
    
def bom_create_view(request):
    if request.method == 'POST':
        form = BillofMaterialsForm(request.POST)
        formset = BillOfMaterialItemForm(request.POST)
        print("FORM valid:", form.is_valid())
        print("FORM errors:", form.errors)
        print("FORMSET valid:", formset.is_valid())
        print("FORMSET errors:", formset.errors)
        if form.is_valid():
            bom = form.save()
            formset.instance = bom
            formset.save()
            messages.success(request, f'BoM for "{bom.product.name}" created successfully!')
            return redirect('bom-list')
    else:
        form = BillofMaterialsForm()
        formset = BomItemFormSet()
    return render(request, 'bom/bom_form.html', {
        'form': form,
        'formset': formset,
        'object': None,
        'products': Product.objects.all().order_by('name'),  # ← qo'shing
    })

def bom_update_view(request, pk):
    bom = get_object_or_404(BillOfMaterials, pk=pk)
    if request.method == 'POST':
        form = BillofMaterialsForm(request.POST, instance=bom)
        formset = BomItemFormSet(request.POST, instance=bom)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            messages.success(request, f'BoM for "{bom.product.name}" updated successfully!')
            return redirect('bom-list')
    else:
        form = BillofMaterialsForm(instance=bom)
        formset = BomItemFormSet(instance=bom)
    return render(request, 'bom/bom_form.html', 
                  {'form': form, 
                   'formset': formset, 
                   'object': bom, 
                   'products': Product.objects.all().order_by('name'),  
                })
