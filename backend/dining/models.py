from django.db import models

class Table(models.Model):
    class Status(models.TextChoices):
        FREE="FREE","Libre"; OCCUPIED="OCCUPIED","Ocupada"; RESERVED="RESERVED","Reservada"
    number = models.PositiveIntegerField(unique=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.FREE)
    def __str__(self): return f"Mesa {self.number} ({self.get_status_display()})"
