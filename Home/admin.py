from django.contrib import admin
from .models import Customer,Cart
@admin.register(Customer)
class CustomerModelAdmin(admin.ModelAdmin):
    list_display=['id','user','locality','city','state','zipcode']




# @admin.register(Cart)
# class CustomerModelAdmin(admin.ModelAdmin):
#     list_display=['user','Prodact','quantity']