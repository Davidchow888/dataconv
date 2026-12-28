from django.contrib import admin
from .models import Product
from .models import Customer
from .models import Salestrx

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'code',
        'description',
        'stock_on_hand',
        'launch_date'
    )

admin.site.register(Product, ProductAdmin)

class CustomerAdmin(admin.ModelAdmin):
    list_display = (
        'code',
        'name',
        'joined_date'
    )

admin.site.register(Customer, CustomerAdmin)

class SalestrxAdmin(admin.ModelAdmin):
    list_display = (
        'customer',
        'product',
        'trx_date',
        'trx_amount'
    )

admin.site.register(Salestrx, SalestrxAdmin)