# apps/manufactures/utils.py

from django.db import transaction
from apps.products.models import Product


def produce(product, quantity):
    bom = product.bom
    items = bom.items.select_related('component').all()

    with transaction.atomic():

        # lock integrity and get fresh data
        component_ids = items.values_list('component_id', flat=True)
        locked_components = Product.objects.select_for_update().in_bulk(component_ids)

        # Do Validation
        errors = []
        for item in items:
            required = item.quantity * quantity
            component = locked_components[item.component_id]  # fresh, locked
            if component.stock < required:
                errors.append(
                    f"'{component.name}': kerak {required}{component.unit}, "
                    f"mavjud {component.stock}{component.unit}"
                )

        if errors:
            raise ValueError("\n".join(errors))

        # integrity is ok, do the production
        for item in items:
            required = item.quantity * quantity
            component = locked_components[item.component_id]
            component.stock -= required
            component.save()

        # add finished product to stock
        product.stock += quantity
        product.save()