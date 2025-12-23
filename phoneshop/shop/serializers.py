from rest_framework import serializers
from .models import Pokupatel, Tovar, Zakaz, ZakazItem


class PokupatelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pokupatel
        fields = '__all__'


class TovarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tovar
        fields = '__all__'


class ZakazItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = ZakazItem
        fields = ['id', 'product', 'product_name', 'quantity', 'price']


class ZakazSerializer(serializers.ModelSerializer):
    items = ZakazItemSerializer(many=True, read_only=True)
    customer_name = serializers.CharField(source='customer.__str__', read_only=True)

    class Meta:
        model = Zakaz
        fields = ['id', 'customer', 'customer_name', 'products', 'status', 
                  'total_amount', 'shipping_address', 'created_at', 'updated_at', 'items']


class ZakazCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Zakaz
        fields = ['customer', 'status', 'total_amount', 'shipping_address']





