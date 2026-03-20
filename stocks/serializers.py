from rest_framework import serializers
from .models import Warehouse, Stock

class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = '__all__'

class StockSerializer(serializers.ModelSerializer):
    warehouse_name = serializers.ReadOnlyField(source='warehouse.name')

    class Meta:
        model = Stock
        fields = ['id', 'warehouse', 'warehouse_name', 'product_name', 'quantity']
