from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Table
from .serializers import TableSerializer

class TableViewSet(viewsets.ModelViewSet):
    queryset = Table.objects.order_by("number")
    serializer_class = TableSerializer
    permission_classes = [permissions.AllowAny]  # luego restringimos

