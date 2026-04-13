from django.contrib import admin
from .models import User, Device, ServerNode, AllocatedPeer

# Register your models here
admin.site.register(User)
admin.site.register(Device)
admin.site.register(ServerNode)
admin.site.register(AllocatedPeer)