# apps/boms/admin.py

from django.contrib import admin
from .models import BillOfMaterials, BillOfMaterialItem


class BillOfMaterialItemInline(admin.TabularInline):
    model = BillOfMaterialItem
    extra = 1
    autocomplete_fields = ('component',)


@admin.register(BillOfMaterials)
class BillOfMaterialsAdmin(admin.ModelAdmin):
    list_display = ('product', 'created_at')
    inlines = [BillOfMaterialItemInline]