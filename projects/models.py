from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import User
from workplan.models import FiscalYear

class Program(models.Model):
    """Higher level program that groups multiple projects"""
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    manager = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='managed_programs')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'programs'
        verbose_name = _('Program')
        verbose_name_plural = _('Programs')

    def __str__(self):
        return f"{self.code} - {self.name}"

class Project(models.Model):
    """Specific project under a program or standalone"""
    STATUS_CHOICES = [
        ('planned', 'Planned'),
        ('active', 'Active'),
        ('on_hold', 'On Hold'),
        ('completed', 'Completed'),
        ('closed', 'Closed'),
    ]

    program = models.ForeignKey(Program, on_delete=models.SET_NULL, null=True, blank=True, related_name='projects')
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planned')
    budget = models.DecimalField(max_digits=15, decimal_places=2)
    manager = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='managed_projects')
    fiscal_years = models.ManyToManyField(FiscalYear, related_name='projects')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'projects'
        verbose_name = _('Project')
        verbose_name_plural = _('Projects')

    def __str__(self):
        return f"{self.code} - {self.name}"

class Stakeholder(models.Model):
    """Stakeholders involved in projects"""
    TYPE_CHOICES = [
        ('donor', 'Donor'),
        ('partner', 'Implementing Partner'),
        ('government', 'Government Body'),
        ('community', 'Community Group'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=255)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    contact_person = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    projects = models.ManyToManyField(Project, related_name='stakeholders', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'stakeholders'
        verbose_name = _('Stakeholder')
        verbose_name_plural = _('Stakeholders')

    def __str__(self):
        return self.name
