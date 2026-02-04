from django.contrib import admin
from .models import FiscalYear, ResultFramework, Indicator, Activity, AnnualWorkplan

@admin.register(FiscalYear)
class FiscalYearAdmin(admin.ModelAdmin):
    list_display = ('name', 'start_date', 'end_date', 'is_current')
    list_filter = ('is_current',)
    search_fields = ('name',)

@admin.register(ResultFramework)
class ResultFrameworkAdmin(admin.ModelAdmin):
    list_display = ('code', 'level', 'fiscal_year', 'parent')
    list_filter = ('level', 'fiscal_year')
    search_fields = ('code', 'description')

@admin.register(Indicator)
class IndicatorAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'result_framework', 'data_type', 'reporting_frequency', 'is_active')
    list_filter = ('data_type', 'reporting_frequency', 'is_active', 'result_framework__fiscal_year')
    search_fields = ('code', 'name', 'definition')

@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'result_framework', 'start_date', 'end_date', 'status')
    list_filter = ('status', 'result_framework__fiscal_year')
    search_fields = ('code', 'name', 'description')

@admin.register(AnnualWorkplan)
class AnnualWorkplanAdmin(admin.ModelAdmin):
    list_display = ('fiscal_year', 'title', 'total_budget', 'status', 'approval_date')
    list_filter = ('status', 'fiscal_year')
    search_fields = ('title', 'description')
    readonly_fields = ('approval_date',)
