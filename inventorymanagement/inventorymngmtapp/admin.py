from django.contrib import admin
from .models import InventoryItem

# Register your models here.

# This allows the 'admin' to access the InventoryItems
admin.site.register(model_or_iterable=InventoryItem)