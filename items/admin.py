
from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):

    list_display = ('id', 'item_name', 'price', 'type')

    search_fields = ('item_name',)

    list_filter = ('type',)