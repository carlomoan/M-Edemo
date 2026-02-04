from .models import AuditLog
from django.utils import timezone

def log_action(user, action, model_name, object_id, changes=None, ip_address=None):
    """
    Utility function to log actions in the system.
    """
    AuditLog.objects.create(
        user=user,
        action=action,
        model_name=model_name,
        object_id=object_id,
        changes=changes,
        timestamp=timezone.now(),
        ip_address=ip_address
    )
