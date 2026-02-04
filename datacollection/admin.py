from django.contrib import admin
from .models import DataCollectionForm, IndicatorData, ActivityReport, DataImportLog

@admin.register(DataCollectionForm)
class DataCollectionFormAdmin(admin.ModelAdmin):
    list_display = ('name', 'form_type', 'indicator', 'is_active', 'created_at')
    list_filter = ('form_type', 'is_active')
    search_fields = ('name', 'description')

@admin.register(IndicatorData)
class IndicatorDataAdmin(admin.ModelAdmin):
    list_display = ('indicator', 'reporting_period', 'period_end_date', 'value', 'status', 'submitted_by')
    list_filter = ('status', 'reporting_period', 'indicator__result_framework__fiscal_year')
    search_fields = ('indicator__name', 'narrative')
    readonly_fields = ('submitted_at', 'reviewed_at_level1', 'reviewed_at_level2', 'reviewed_at_level3', 'approved_at')

@admin.register(ActivityReport)
class ActivityReportAdmin(admin.ModelAdmin):
    list_display = ('activity', 'reporting_period_end', 'budget_utilized', 'progress_percentage', 'status')
    list_filter = ('status', 'activity__result_framework__fiscal_year')
    search_fields = ('activity__name', 'activities_conducted')
    readonly_fields = ('submitted_at', 'reviewed_at')

@admin.register(DataImportLog)
class DataImportLogAdmin(admin.ModelAdmin):
    list_display = ('file_name', 'file_type', 'status', 'total_records', 'successful_records', 'imported_at')
    list_filter = ('status', 'file_type')
    readonly_fields = ('imported_at', 'completed_at')
