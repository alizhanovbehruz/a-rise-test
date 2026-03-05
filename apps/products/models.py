from django.db import models
from django.db.models import CheckConstraint, Q

class ProductUnitType(models.TextChoices):
    PCS = 'pcs', 'Pieces'
    G = 'g', 'Grams'
    LITERS = 'liters', 'Liters'
    

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    stock = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    unit = models.CharField(max_length=10, choices=ProductUnitType.choices, default=ProductUnitType.G)


    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Product Warehouse'
        verbose_name_plural = 'Products Warehouse'
        constraints = [
            CheckConstraint(condition=models.Q(stock__gte=0), name='stock_non_negative')
        ]