from rest_framework import serializers

class MenuSerializers(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    restaurant_name = serializers.CharField(max_length=100)
    menu_name = serializers.CharField(max_length=100)
    category = serializers.CharField(max_length=100)
    price = serializers.FloatField()
    spicy_level = serializers.IntegerField()
    is_available = serializers.BooleanField()
    description = serializers.CharField(max_length=1000)
    created_at = serializers.DateTimeField(read_only=True)