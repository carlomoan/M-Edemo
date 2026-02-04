from django import forms
from .models import ReportTemplate, GeneratedReport, Dashboard

class ReportTemplateForm(forms.ModelForm):
    class Meta:
        model = ReportTemplate
        fields = ['name', 'description', 'report_type', 'template_structure', 'includes_charts', 'includes_tables', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'template_structure': forms.Textarea(attrs={'rows': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-control'})
            else:
                field.widget.attrs.update({'class': 'form-check-input'})

class GeneratedReportForm(forms.ModelForm):
    class Meta:
        model = GeneratedReport
        fields = ['template', 'title', 'fiscal_year', 'period_start', 'period_end', 'format', 'filters_applied']
        widgets = {
            'period_start': forms.DateInput(attrs={'type': 'date'}),
            'period_end': forms.DateInput(attrs={'type': 'date'}),
            'filters_applied': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

class DashboardForm(forms.ModelForm):
    class Meta:
        model = Dashboard
        fields = ['name', 'description', 'role', 'widgets', 'is_default']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'widgets': forms.Textarea(attrs={'rows': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-control'})
            else:
                field.widget.attrs.update({'class': 'form-check-input'})
