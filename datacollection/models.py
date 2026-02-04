from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import User
from workplan.models import Indicator, Activity

class DataCollectionForm(models.Model):
    """Digital data collection forms"""
    
    FORM_TYPE_CHOICES = [
        ('indicator', 'Indicator Data'),
        ('activity', 'Activity Report'),
        ('survey', 'Survey'),
        ('assessment', 'Assessment'),
    ]
    
    name = models.CharField(max_length=500)
    description = models.TextField()
    form_type = models.CharField(max_length=20, choices=FORM_TYPE_CHOICES)
    indicator = models.ForeignKey(Indicator, on_delete=models.CASCADE, null=True, blank=True, related_name='forms')
    form_structure = models.JSONField()  # Store form fields as JSON
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'data_collection_forms'
        ordering = ['name']
        verbose_name = _('Data Collection Form')
        verbose_name_plural = _('Data Collection Forms')
    
    def __str__(self):
        return self.name


class IndicatorData(models.Model):
    """Quantitative and Qualitative data for indicators"""
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('review_level1', 'Review Level 1'),
        ('review_level2', 'Review Level 2'),
        ('review_level3', 'Review Level 3'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    
    PERIOD_CHOICES = [
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('semi_annual', 'Semi-Annual'),
        ('annual', 'Annual'),
    ]
    
    indicator = models.ForeignKey(Indicator, on_delete=models.CASCADE, related_name='data_entries')
    reporting_period = models.CharField(max_length=20, choices=PERIOD_CHOICES)
    period_start_date = models.DateField()
    period_end_date = models.DateField()
    
    # Quantitative data
    value = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    
    # Qualitative data
    narrative = models.TextField(blank=True)
    
    # Disaggregated data (stored as JSON)
    disaggregated_data = models.JSONField(null=True, blank=True)
    
    # Attachments
    supporting_documents = models.FileField(upload_to='indicator_data/', null=True, blank=True)
    
    # Workflow
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    submitted_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='submitted_data')
    submitted_at = models.DateTimeField(null=True, blank=True)
    
    reviewed_by_level1 = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_level1_data')
    reviewed_at_level1 = models.DateTimeField(null=True, blank=True)
    review_comments_level1 = models.TextField(blank=True)
    
    reviewed_by_level2 = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_level2_data')
    reviewed_at_level2 = models.DateTimeField(null=True, blank=True)
    review_comments_level2 = models.TextField(blank=True)
    
    reviewed_by_level3 = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_level3_data')
    reviewed_at_level3 = models.DateTimeField(null=True, blank=True)
    review_comments_level3 = models.TextField(blank=True)
    
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_data')
    approved_at = models.DateTimeField(null=True, blank=True)
    approval_comments = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'indicator_data'
        ordering = ['-period_end_date']
        verbose_name = _('Indicator Data')
        verbose_name_plural = _('Indicator Data')
    
    def __str__(self):
        return f"{self.indicator.code} - {self.reporting_period} - {self.period_end_date}"


class ActivityReport(models.Model):
    """Activity implementation reports"""
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, related_name='reports')
    reporting_period_start = models.DateField()
    reporting_period_end = models.DateField()
    
    # Implementation details
    activities_conducted = models.TextField()
    outputs_achieved = models.TextField()
    challenges = models.TextField(blank=True)
    lessons_learned = models.TextField(blank=True)
    next_steps = models.TextField(blank=True)
    
    # Budget utilization
    budget_utilized = models.DecimalField(max_digits=15, decimal_places=2)
    budget_variance_explanation = models.TextField(blank=True)
    
    # Progress
    progress_percentage = models.IntegerField(default=0)  # 0-100
    
    # Attachments
    supporting_documents = models.FileField(upload_to='activity_reports/', null=True, blank=True)
    photos = models.FileField(upload_to='activity_photos/', null=True, blank=True)
    
    # Workflow
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    submitted_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='submitted_activity_reports')
    submitted_at = models.DateTimeField(null=True, blank=True)
    reviewed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_activity_reports')
    reviewed_at = models.DateTimeField(null=True, blank=True)
    review_comments = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'activity_reports'
        ordering = ['-reporting_period_end']
        verbose_name = _('Activity Report')
        verbose_name_plural = _('Activity Reports')
    
    def __str__(self):
        return f"{self.activity.code} - {self.reporting_period_end}"


class DataImportLog(models.Model):
    """Track bulk data imports"""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('partial', 'Partially Completed'),
    ]
    
    file_name = models.CharField(max_length=500)
    file_type = models.CharField(max_length=20)  # xlsx, csv, json, xml
    uploaded_file = models.FileField(upload_to='imports/')
    total_records = models.IntegerField(default=0)
    successful_records = models.IntegerField(default=0)
    failed_records = models.IntegerField(default=0)
    error_log = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    imported_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    imported_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'data_import_logs'
        ordering = ['-imported_at']
        verbose_name = _('Data Import Log')
        verbose_name_plural = _('Data Import Logs')
    
    def __str__(self):
        return f"{self.file_name} - {self.status}"
