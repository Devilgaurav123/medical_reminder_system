from django.contrib import admin
from .models import Medicine, Sale

@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ('name', 'company', 'category', 'quantity', 'price')
    list_filter = ('company', 'category')
    search_fields = ('name', 'company', 'category')

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ('medicine', 'quantity_sold', 'sale_date')
    list_filter = ('sale_date', 'medicine__company', 'medicine__category')
    search_fields = ('medicine__name', 'medicine__company')
