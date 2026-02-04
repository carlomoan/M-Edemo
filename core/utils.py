import json
from django.db.models import Model
from django.core.serializers.json import DjangoJSONEncoder
from .models import AuditLog
from django.utils import timezone

class AuditLogEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, Model):
            return str(obj)
        return super().default(obj)

def log_action(user, action, model_name, object_id, changes=None, ip_address=None):
    """
    Utility function to log actions in the system.
    Handles JSON serialization of model objects in changes.
    """
    if changes:
        # Pre-serialize or ensure serializable
        try:
            changes = json.loads(json.dumps(changes, cls=AuditLogEncoder))
        except Exception:
            changes = {"error": "Could not serialize changes", "raw": str(changes)}

    AuditLog.objects.create(
        user=user,
        action=action,
        model_name=model_name,
        object_id=object_id,
        changes=changes,
        timestamp=timezone.now(),
        ip_address=ip_address
    )
