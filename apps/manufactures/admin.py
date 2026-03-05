# apps/manufactures/admin.py

from django.contrib import admin
from .models import ManufacturingOrder


@admin.register(ManufacturingOrder)
class ManufacturingOrderAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'status', 'created_at')
    list_filter = ('status',)
    readonly_fields = ('created_at',)