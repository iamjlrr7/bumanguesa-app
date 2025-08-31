from rest_framework import serializers
from .models import Order, OrderItem
from menu.models import MenuItem

class OrderItemWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ["menu_item","quantity","unit_price","notes"]

class OrderItemReadSerializer(serializers.ModelSerializer):
    menu_item_name = serializers.CharField(source="menu_item.name", read_only=True)
    class Meta:
        model = OrderItem
        fields = ["id","menu_item","menu_item_name","quantity","unit_price","notes"]

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemReadSerializer(many=True, read_only=True)
    items_payload = OrderItemWriteSerializer(many=True, write_only=True, required=False)

    class Meta:
        model = Order
        fields = ["id","table","waiter","status","notes","subtotal","total","created_at","updated_at",
                  "items","items_payload"]

    def create(self, validated):
        items = validated.pop("items_payload", [])
        order = Order.objects.create(**validated)
        # Si no traen unit_price, usa el del MenuItem
        to_create = []
        for it in items:
            if not it.get("unit_price"):
                it["unit_price"] = MenuItem.objects.get(pk=it["menu_item"].id).price
            to_create.append(OrderItem(order=order, **it))
        if to_create:
            OrderItem.objects.bulk_create(to_create)
            order.recalc()
        return order
