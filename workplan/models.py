from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import User

class FiscalYear(models.Model):
    """Fiscal Year Management"""
    name = models.CharField(max_length=20, unique=True)  # e.g., "FY 2024/2025"
    start_date = models.DateField()
    end_date = models.DateField()
    is_current = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'fiscal_years'
        ordering = ['-start_date']
        verbose_name = _('Fiscal Year')
        verbose_name_plural = _('Fiscal Years')
    
    def __str__(self):
        return self.name


class ResultFramework(models.Model):
    """Logical Framework - Results Chain"""
    
    LEVEL_CHOICES = [
        ('impact', 'Impact'),
        ('outcome', 'Outcome'),
        ('output', 'Output'),
    ]
    
    fiscal_year = models.ForeignKey(FiscalYear, on_delete=models.CASCADE, related_name='results')
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    code = models.CharField(max_length=50)  # e.g., "O1.1"
    description = models.TextField()
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'result_frameworks'
        ordering = ['code']
        unique_together = ['fiscal_year', 'code']
        verbose_name = _('Result Framework')
        verbose_name_plural = _('Result Frameworks')
    
    def __str__(self):
        return f"{self.code} - {self.description[:50]}"


class Indicator(models.Model):
    """Performance Indicators linked to Results Framework"""
    
    DATA_TYPE_CHOICES = [
        ('quantitative', 'Quantitative'),
        ('qualitative', 'Qualitative'),
        ('both', 'Both'),
    ]
    
    FREQUENCY_CHOICES = [
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('semi_annual', 'Semi-Annual'),
        ('annual', 'Annual'),
    ]
    
    result_framework = models.ForeignKey(ResultFramework, on_delete=models.CASCADE, related_name='indicators')
    code = models.CharField(max_length=50)
    name = models.CharField(max_length=500)
    definition = models.TextField()
    data_type = models.CharField(max_length=20, choices=DATA_TYPE_CHOICES)
    unit_of_measure = models.CharField(max_length=100, blank=True)
    baseline_value = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    baseline_year = models.IntegerField(null=True, blank=True)
    annual_target = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    reporting_frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES)
    data_source = models.CharField(max_length=500)
    responsible_person = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='indicators')
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_indicators')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'indicators'
        ordering = ['code']
        verbose_name = _('Indicator')
        verbose_name_plural = _('Indicators')
    
    def __str__(self):
        return f"{self.code} - {self.name}"
    
    def get_progress_percentage(self):
        """Calculate progress towards annual target"""
        if not self.annual_target or self.annual_target == 0:
            return 0
        
        try:
            from datacollection.models import IndicatorData
            total_achieved = IndicatorData.objects.filter(
                indicator=self,
                status='approved'
            ).aggregate(models.Sum('value'))['value__sum'] or 0
            
            return (float(total_achieved) / float(self.annual_target)) * 100
        except (ImportError, Exception):
            return 0


class Activity(models.Model):
    """Activities linked to outputs"""
    
    STATUS_CHOICES = [
        ('planned', 'Planned'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
        ('delayed', 'Delayed'),
        ('cancelled', 'Cancelled'),
    ]
    
    result_framework = models.ForeignKey(ResultFramework, on_delete=models.CASCADE, related_name='activities')
    code = models.CharField(max_length=50)
    name = models.CharField(max_length=500)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    budget_allocated = models.DecimalField(max_digits=15, decimal_places=2)
    budget_spent = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    responsible_person = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='activities')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planned')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_activities')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'activities'
        ordering = ['code']
        verbose_name = _('Activity')
        verbose_name_plural = _('Activities')
    
    def __str__(self):
        return f"{self.code} - {self.name}"


class AnnualWorkplan(models.Model):
    """Annual Workplan and Budget"""
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    
    fiscal_year = models.ForeignKey(FiscalYear, on_delete=models.CASCADE, related_name='workplans')
    title = models.CharField(max_length=500)
    description = models.TextField()
    total_budget = models.DecimalField(max_digits=15, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    submitted_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='submitted_workplans')
    reviewed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_workplans')
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_workplans')
    review_comments = models.TextField(blank=True)
    approval_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'annual_workplans'
        ordering = ['-fiscal_year__start_date']
        verbose_name = _('Annual Workplan')
        verbose_name_plural = _('Annual Workplans')
    
    def __str__(self):
        return f"{self.fiscal_year} - {self.title}"
