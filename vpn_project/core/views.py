from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.core.cache import cache
from .models import ServerNode, Device, AllocatedPeer
from .serializers import ServerNodeSerializer
import uuid

def standardize_response(data=None, error=None, trace_id=None, status_code=200):
    return Response({
        "data": data or {},
        "meta": {},
        "error": error,
        "trace_id": trace_id or str(uuid.uuid4())
    }, status=status_code)

class ServerNodeListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        # Implementation of caching requirement
        cache_key = 'server_nodes_list'
        cached_data = cache.get(cache_key)
        
        if cached_data:
            return standardize_response(data=cached_data)

        servers = ServerNode.objects.filter(is_active=True).order_by('current_load_percent')
        
        # Free users only see non-premium nodes
        device_id = request.headers.get('X-Device-ID')
        if not request.user.is_authenticated:
            servers = servers.filter(is_premium_only=False)

        serializer = ServerNodeSerializer(servers, many=True)
        cache.set(cache_key, serializer.data, timeout=60) # Cache for 60 seconds
        return standardize_response(data=serializer.data)

class DeviceAuthView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        device_id = request.data.get('device_identifier')
        os_type = request.data.get('os_type')
        
        device, created = Device.objects.get_or_create(
            device_identifier=device_id,
            defaults={'os_type': os_type}
        )
        return standardize_response(data={"device_id": str(device.id)})

class TunnelAllocateView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        # Authentication check
        device_identifier = request.headers.get('X-Device-ID')
        is_premium = request.user.is_authenticated and request.user.is_premium

        # Note: Implement Token Bucket rate limiting via Redis here (FR-BE-002)
        
        server_node_id = request.data.get('server_node_id')
        protocol = request.data.get('protocol')
        
        try:
            server = ServerNode.objects.get(id=server_node_id, is_active=True)
        except ServerNode.DoesNotExist:
            return standardize_response(
                error={"code": "NOT_FOUND", "message": "Server unavailable"}, 
                status_code=404
            )

        if server.is_premium_only and not is_premium:
            return standardize_response(
                error={"code": "FORBIDDEN", "message": "Premium server only"}, 
                status_code=403
            )

        # Placeholder: Call internal services to generate WG/Xray config via SSH/API
        mock_config = f"Generate {protocol} config for IP {server.ip_address}"

        return standardize_response(data={"config": mock_config, "protocol": protocol})