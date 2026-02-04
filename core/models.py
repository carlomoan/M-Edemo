from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    """Extended User model with additional fields"""
    
    ROLE_CHOICES = [
        ('viewer', 'Viewer'),
        ('data_entry', 'Data Entry'),
        ('data_editor', 'Data Editor'),
        ('reviewer_level1', 'Reviewer Level 1'),
        ('reviewer_level2', 'Reviewer Level 2'),
        ('reviewer_level3', 'Reviewer Level 3'),
        ('administrator', 'Administrator'),
        ('super_administrator', 'Super Administrator'),
    ]
    
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default='viewer')
    phone = models.CharField(max_length=20, blank=True)
    organization = models.CharField(max_length=200, blank=True)
    department = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'users'
        verbose_name = _('User')
        verbose_name_plural = _('Users')
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"
    
    def has_permission(self, permission_name):
        """Check if user has specific permission based on role"""
        permissions_map = {
            'viewer': ['view'],
            'data_entry': ['view', 'add'],
            'data_editor': ['view', 'add', 'change'],
            'reviewer_level1': ['view', 'add', 'change', 'review_level1'],
            'reviewer_level2': ['view', 'add', 'change', 'review_level1', 'review_level2'],
            'reviewer_level3': ['view', 'add', 'change', 'review_level1', 'review_level2', 'review_level3'],
            'administrator': ['view', 'add', 'change', 'delete', 'review_level1', 'review_level2', 'review_level3', 'approve'],
            'super_administrator': ['all'],
        }
        
        if self.role == 'super_administrator':
            return True
        
        return permission_name in permissions_map.get(self.role, [])


class AuditLog(models.Model):
    """Track all changes in the system"""
    
    ACTION_CHOICES = [
        ('create', 'Create'),
        ('update', 'Update'),
        ('delete', 'Delete'),
        ('approve', 'Approve'),
        ('reject', 'Reject'),
        ('review', 'Review'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    model_name = models.CharField(max_length=100)
    object_id = models.IntegerField()
    changes = models.JSONField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    
    class Meta:
        db_table = 'audit_logs'
        ordering = ['-timestamp']
        verbose_name = _('Audit Log')
        verbose_name_plural = _('Audit Logs')
    
    def __str__(self):
        return f"{self.user} - {self.action} - {self.model_name} - {self.timestamp}"