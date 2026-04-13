from celery import shared_task
from django.utils.timezone import now
from datetime import timedelta
from .models import ServerNode, AllocatedPeer
import logging

logger = logging.getLogger(__name__)

@shared_task(bind=True, max_retries=3)
def sync_server_health(self):
    """Runs every 1 minute. Polls nodes for load percent."""
    nodes = ServerNode.objects.filter(is_active=True)
    for node in nodes:
        try:
            # Placeholder: Poll actual server agent
            # response = requests.get(f"http://{node.ip_address}:8080/metrics", timeout=5)
            # node.current_load_percent = response.json().get('cpu_load')
            pass
        except Exception as exc:
            logger.error(f"Failed to sync node {node.id}: {exc}")
            # Exponential backoff on failure
            raise self.retry(exc=exc, countdown=2 ** self.request.retries)

@shared_task
def cleanup_stale_peers():
    """Runs every 15 minutes. Deletes peers inactive for 24+ hours."""
    cutoff_time = now() - timedelta(hours=24)
    stale_peers = AllocatedPeer.objects.filter(allocated_at__lt=cutoff_time)
    count = stale_peers.count()
    stale_peers.delete()
    logger.info(f"Cleaned up {count} stale peers.")