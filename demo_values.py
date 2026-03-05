# demo_values.py (BASE_DIR da)

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from apps.products.models import Product
from apps.boms.models import BillOfMaterials, BillOfMaterialItem
from apps.manufactures.models import ManufacturingOrder

# Mahsulotlar
sugar = Product.objects.create(name='Sugar', unit='g', stock=1000)
cocoa = Product.objects.create(name='Cocoa Powder', unit='g', stock=600)
chocolate = Product.objects.create(name='Dark Chocolate', unit='pcs', stock=0)

# BoM
bom = BillOfMaterials.objects.create(product=chocolate)
BillOfMaterialItem.objects.create(bom=bom, component=sugar, quantity=20)
BillOfMaterialItem.objects.create(bom=bom, component=cocoa, quantity=50)

# Manufacturing Order
ManufacturingOrder.objects.create(product=chocolate, quantity=5)

print('✅ Demo data muvaffaqiyatli yaratildi!')