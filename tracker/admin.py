
from django.contrib import admin
from .models import Item

admin.site.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'expiry_date', 'barcode', 'added_date']
    search_fields = ['name', 'barcode']