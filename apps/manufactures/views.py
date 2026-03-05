# apps/manufactures/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.generic import ListView
from .forms import ManufacturingOrderForm
from .models import ManufacturingOrder, ManufacturingStatus
from .utils import produce
from apps.boms.models import BillOfMaterials


class ManufacturingOrderListView(ListView):
    model = ManufacturingOrder
    template_name = 'manufactures/order_list.html'
    context_object_name = 'orders'

    def get_queryset(self):
        return ManufacturingOrder.objects.select_related('product').order_by('-created_at')

#Orderni Yaratish 
def order_create_view(request):
    if request.method == 'POST':
        form = ManufacturingOrderForm(request.POST)
        if form.is_valid():
            order = form.save()
            print(f'Buyurtma yaratildi: {order}')
            messages.success(request, f'Buyurtma #{order.pk} muvaffaqiyatli yaratildi.')
            return redirect('order-list')
    else:
        form = ManufacturingOrderForm()

    return render(request, 'manufactures/order_create.html', {'form': form})


def produce_view(request, pk):
    order = get_object_or_404(ManufacturingOrder, pk=pk)
    
    # Materials tekshiruvi view da (birdan page ni ozida bu kam mahsulot deydi)
    materials = []
    has_low = False
    if hasattr(order.product, 'bom'):
        for item in order.product.bom.items.select_related('component'):
            required = item.quantity * order.quantity
            enough = item.component.stock >= required
            if not enough:
                has_low = True
            materials.append({
                'name': item.component.name,
                'unit': item.component.unit,
                'quantity': item.quantity,
                'required': required,
                'stock': item.component.stock,
                'enough': enough,
            })


    if request.method == 'POST':

        if order.status == ManufacturingStatus.COMPLETED:
            messages.error(request, 'Bu buyurtma allaqachon bajarilgan.')
            return redirect('order-list')

        try:

            produce(order.product, order.quantity)
            order.status = ManufacturingStatus.COMPLETED
            order.save(update_fields=['status'])
            messages.success(
                request,
                f'{order.quantity} dona "{order.product.name}" muvaffaqiyatli ishlab chiqarildi!'
            )

        except BillOfMaterials.DoesNotExist:
            messages.error(request, f'"{order.product.name}" uchun Bill of Materials topilmadi.')

        except ValueError as e:
            messages.error(request, str(e))

        return redirect('order-list')

    return render(request, 'manufactures/produce_confirm.html', {
        'order': order,
        'materials': materials,
        'has_low': has_low,
    })