from django.contrib import admin
from Admin.models import Product

# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "brand", "category", "quantity", "price")
admin.site.register(Product, ProductAdmin)
