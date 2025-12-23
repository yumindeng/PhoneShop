from django.contrib import admin
from .models import Pokupatel, Tovar, Zakaz, ZakazItem


class ZakazItemInline(admin.TabularInline):
    model = ZakazItem
    extra = 1


@admin.register(Pokupatel)
class PokupatelAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'phone', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('first_name', 'last_name', 'email', 'phone')
    ordering = ('-created_at',)


@admin.register(Tovar)
class TovarAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'brand', 'model', 'price', 'stock', 'created_at')
    list_filter = ('brand', 'created_at')
    search_fields = ('name', 'brand', 'model', 'description')
    ordering = ('-created_at',)


@admin.register(Zakaz)
class ZakazAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'status', 'total_amount', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer__first_name', 'customer__last_name')
    ordering = ('-created_at',)
    inlines = [ZakazItemInline]


@admin.register(ZakazItem)
class ZakazItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'product', 'quantity', 'price')
    list_filter = ('order',)
