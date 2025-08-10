from django.contrib import admin

# Register your models here.
from app1.models import Products

class ProductAdmin(admin.ModelAdmin):
    list_display = ['id','name','role']
    ordering = ['id']

admin.site.register(Products,ProductAdmin)