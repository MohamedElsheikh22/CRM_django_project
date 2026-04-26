from django.contrib import admin
from .models import Record, Category
# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    fields = ['category']

@admin.register(Record)
class RecordAdmin(admin.ModelAdmin):
    list_display = [
        'category',
        'firstname',
        'lastname',
        'phone',
        'address',
        'tall',
        'weight',
    ]
