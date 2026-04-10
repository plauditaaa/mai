from django.contrib import admin
from .models import Product
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'seller','is_active')
    list_editable = ('price',  'is_active')

    list_filter = ('is_active','seller')
    search_fields = ('title','description')
# Register your models here.
