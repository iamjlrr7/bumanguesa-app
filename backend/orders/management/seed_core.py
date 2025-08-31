from django.core.management.base import BaseCommand
from orders.models import PaymentMethod, ModifierGroup, Modifier

class Command(BaseCommand):
    help = "Semilla de métodos de pago y grupos de modificadores básicos"

    def handle(self, *args, **kwargs):
        for code, name in [("CASH","Efectivo"), ("CARD","Tarjeta"), ("NEQUI","Nequi")]:
            PaymentMethod.objects.get_or_create(code=code, defaults={"name": name})
        g, _ = ModifierGroup.objects.get_or_create(name="Guarnición", defaults={"required": False, "max_select": 1})
        for n, p in [("Papas a la francesa", 0), ("Ensalada", 0), ("Papa criolla", 0)]:
            Modifier.objects.get_or_create(group=g, name=n, defaults={"price_delta": p})
        self.stdout.write(self.style.SUCCESS("✓ Semillas creadas"))
