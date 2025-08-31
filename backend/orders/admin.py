# orders/admin.py
from django.contrib import admin
from . import models

@admin.register(models.TableSession)
class TableSessionAdmin(admin.ModelAdmin):
    list_display = ("id", "table", "waiter", "opened_at", "closed_at", "guests")
    list_filter = ("waiter", "table", "closed_at")
    search_fields = ("table__number", "waiter__username")

class OrderItemInline(admin.TabularInline):
    model = models.OrderItem
    extra = 0

@admin.register(models.Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "session", "waiter", "status", "created_at")
    list_filter = ("status", "waiter")
    date_hierarchy = "created_at"
    inlines = [OrderItemInline]

admin.site.register(models.OrderItem)
admin.site.register(models.ModifierGroup)
admin.site.register(models.Modifier)
admin.site.register(models.MenuItemModifier)
admin.site.register(models.OrderItemModifier)
admin.site.register(models.Invoice)
admin.site.register(models.InvoiceItem)
admin.site.register(models.PaymentMethod)
admin.site.register(models.Payment)
