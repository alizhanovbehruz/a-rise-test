from django.db import models
from apps.products.models import Product
# Create your models here.


class BillOfMaterials(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, related_name='bom')
    created_at = models.DateTimeField(auto_now_add=True)    

    class Meta:
        verbose_name = 'Bill of Material'
        verbose_name_plural = 'Bills of Materials'



class BillOfMaterialItem(models.Model):
    bom = models.ForeignKey(BillOfMaterials, on_delete=models.CASCADE, related_name='items')
    component = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'Bill of Material Item'
        verbose_name_plural = 'Bills of Material Items'