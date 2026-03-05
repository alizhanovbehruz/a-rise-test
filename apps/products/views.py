from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView
from .models import Product
from .forms import ProductForm
from django.contrib import messages


class ProductListView(ListView):
    model = Product
    template_name = 'product/product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        return Product.objects.order_by('name')


class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'product/product_form.html'
    success_url = reverse_lazy('product-list')

    def form_valid(self, form):
        messages.success(self.request, f'"{form.instance.name}" muvaffaqiyatli yaratildi!')
        return super().form_valid(form)
    
class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'product/product_form.html'
    success_url = reverse_lazy('product-list')

    def form_valid(self, form):
        messages.success(self.request, f'"{form.instance.name}" muvaffaqiyatli yangilandi!')
        return super().form_valid(form)
