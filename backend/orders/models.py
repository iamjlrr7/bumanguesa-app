# orders/models.py
from django.db import models
from django.contrib.auth import get_user_model
from dining.models import Table
from menu.models import MenuItem

User = get_user_model()

class TableSession(models.Model):
    table = models.ForeignKey(Table, on_delete=models.PROTECT, related_name="sessions")
    opened_at = models.DateTimeField(auto_now_add=True)
    closed_at = models.DateTimeField(null=True, blank=True)
    guests = models.PositiveSmallIntegerField(default=1)
    waiter = models.ForeignKey(User, on_delete=models.PROTECT, related_name="table_sessions")
    class Meta:
        indexes = [models.Index(fields=["table", "closed_at"])]
        ordering = ["-opened_at"]
    def __str__(self):
        return f"Sesión Mesa {self.table.number} ({'abierta' if not self.closed_at else 'cerrada'})"

class Order(models.Model):
    class Status(models.TextChoices):
        NEW = "NEW", "Nuevo"
        IN_KITCHEN = "KIT", "Cocina"
        READY = "RDY", "Listo"
        DELIVERED = "DEL", "Entregado"
        VOID = "VOID", "Anulado"

    # Hacemos opcional por ahora para evitar el prompt de valor por defecto
    session = models.ForeignKey(
        TableSession, on_delete=models.CASCADE, related_name="orders",
        null=True, blank=True
    )
    waiter = models.ForeignKey(
        User, on_delete=models.PROTECT, related_name="orders",
        null=True, blank=True
    )
    status = models.CharField(max_length=4, choices=Status.choices, default=Status.NEW)
    note = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        mesa = self.session.table.number if self.session else "?"
        return f"Pedido #{self.id} Mesa {mesa} ({self.get_status_display()})"
    
    class OrderItem(models.Model):
    order = models.ForeignKey('orders.Order', on_delete=models.CASCADE, related_name='items')
    item = models.ForeignKey('menu.MenuItem', on_delete=models.PROTECT)
    quantity = models.PositiveSmallIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    note = models.CharField(max_length=120, blank=True)

    def line_total(self):
        return self.quantity * self.unit_price


# ... (el resto igual: OrderItem, Modifier*, Invoice*, Payment*, etc.)
