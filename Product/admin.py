from django.contrib import admin
from .models import Product, Order


class ProductAdmin(admin.ModelAdmin):
    list_display = ['id','name','price','category']
    
    fields = ['name','category','description','price','image']
    
    readonly_fields = ['slug','created','last_updated']


admin.site.register(Product, ProductAdmin)


class OrderAdmin(admin.ModelAdmin):
    list_display = ['id','product','count','cost','order_by']
    
    fields = ['product','count','cost','name','address','delivered']
    
    readonly_fields = ['slug','order_by','created','last_updated']


admin.site.register(Order, OrderAdmin)