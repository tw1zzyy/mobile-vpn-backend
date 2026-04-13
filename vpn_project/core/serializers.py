from rest_framework import serializers
from .models import ServerNode

class ServerNodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServerNode
        fields = ['id', 'city', 'region_code', 'current_load_percent', 'supported_protocols', 'is_premium_only']