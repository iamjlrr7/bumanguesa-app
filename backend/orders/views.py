from rest_framework import viewsets, permissions
from .models import Order
from .serializers import OrderSerializer

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.select_related("table","waiter").prefetch_related("items")
    serializer_class = OrderSerializer
    permission_classes = [permissions.AllowAny]  # luego restringimos con JWT
