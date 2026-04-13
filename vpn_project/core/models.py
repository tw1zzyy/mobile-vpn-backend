import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.postgres.fields import ArrayField

class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True, null=True, blank=True)
    is_premium = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

class Device(models.Model):
    OS_CHOICES = [
        ('ios', 'iOS'),
        ('android', 'Android'),
        ('windows', 'Windows'),
        ('mac', 'macOS'),
        ('linux', 'Linux'),
    ]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    device_identifier = models.CharField(max_length=255, unique=True, db_index=True)
    os_type = models.CharField(max_length=20, choices=OS_CHOICES)

class ServerNode(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    ip_address = models.GenericIPAddressField()
    hostname = models.CharField(max_length=255)
    region_code = models.CharField(max_length=2, db_index=True) # ISO 3166
    city = models.CharField(max_length=100)
    supported_protocols = ArrayField(models.CharField(max_length=10)) # e.g., ['wg', 'ovpn', 'xray']
    current_load_percent = models.SmallIntegerField(default=0)
    is_premium_only = models.BooleanField(default=False, db_index=True)
    is_active = models.BooleanField(default=True, db_index=True)

class AllocatedPeer(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    server_node = models.ForeignKey(ServerNode, on_delete=models.CASCADE)
    device = models.ForeignKey(Device, on_delete=models.CASCADE)
    internal_ip = models.GenericIPAddressField()
    public_key = models.CharField(max_length=255, null=True, blank=True) # For WireGuard
    protocol = models.CharField(max_length=10)
    allocated_at = models.DateTimeField(auto_now_add=True)