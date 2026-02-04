from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import User
from workplan.models import FiscalYear, ResultFramework, Indicator

class ReportTemplate(models.Model):
    """Pre-defined report templates"""
    
    REPORT_TYPE_CHOICES = [
        ('monthly', 'Monthly Report'),
        ('quarterly', 'Quarterly Report'),
        ('semi_annual', 'Semi-Annual Report'),
        ('annual', 'Annual Report'),
        ('results_framework', 'Results Framework Report'),
        ('indicator_performance', 'Indicator Performance Report'),
        ('activity_status', 'Activity Status Report'),
        ('budget_utilization', 'Budget Utilization Report'),
        ('custom', 'Custom Report'),
    ]
    
    name = models.CharField(max_length=500)
    description = models.TextField()
    report_type = models.CharField(max_length=50, choices=REPORT_TYPE_CHOICES)
    template_structure = models.JSONField()  # Define report sections and data sources
    includes_charts = models.BooleanField(default=True)
    includes_tables = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'report_templates'
        ordering = ['name']
        verbose_name = _('Report Template')
        verbose_name_plural = _('Report Templates')
    
    def __str__(self):
        return self.name


class GeneratedReport(models.Model):
    """Generated reports for tracking"""
    
    STATUS_CHOICES = [
        ('generating', 'Generating'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    FORMAT_CHOICES = [
        ('pdf', 'PDF'),
        ('excel', 'Excel'),
        ('word', 'Word'),
        ('html', 'HTML'),
    ]
    
    template = models.ForeignKey(ReportTemplate, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=500)
    fiscal_year = models.ForeignKey(FiscalYear, on_delete=models.SET_NULL, null=True, blank=True)
    period_start = models.DateField()
    period_end = models.DateField()
    format = models.CharField(max_length=20, choices=FORMAT_CHOICES, default='pdf')
    file_path = models.FileField(upload_to='reports/', null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='generating')
    filters_applied = models.JSONField(null=True, blank=True)  # Store report filters
    generated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    generated_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'generated_reports'
        ordering = ['-generated_at']
        verbose_name = _('Generated Report')
        verbose_name_plural = _('Generated Reports')
    
    def __str__(self):
        return f"{self.title} - {self.generated_at.strftime('%Y-%m-%d')}"


class Dashboard(models.Model):
    """Dashboard configurations for different user roles"""
    
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    role = models.CharField(max_length=50)  # Which role this dashboard is for
    widgets = models.JSONField()  # Dashboard widget configuration
    is_default = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'dashboards'
        ordering = ['name']
        verbose_name = _('Dashboard')
        verbose_name_plural = _('Dashboards')
    
    def __str__(self):
        return self.name
