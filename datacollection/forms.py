from django import forms
from .models import DataCollectionForm, IndicatorData, ActivityReport

class DataCollectionFormForm(forms.ModelForm):
    class Meta:
        model = DataCollectionForm
        fields = ['name', 'description', 'form_type', 'indicator', 'form_structure', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'form_structure': forms.Textarea(attrs={'rows': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-control'})
            else:
                field.widget.attrs.update({'class': 'form-check-input'})

class IndicatorDataForm(forms.ModelForm):
    class Meta:
        model = IndicatorData
        fields = [
            'indicator', 'reporting_period', 'period_start_date', 
            'period_end_date', 'value', 'narrative', 
            'disaggregated_data', 'supporting_documents'
        ]
        widgets = {
            'period_start_date': forms.DateInput(attrs={'type': 'date'}),
            'period_end_date': forms.DateInput(attrs={'type': 'date'}),
            'narrative': forms.Textarea(attrs={'rows': 3}),
            'disaggregated_data': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

class ActivityReportForm(forms.ModelForm):
    class Meta:
        model = ActivityReport
        fields = [
            'activity', 'reporting_period_start', 'reporting_period_end',
            'activities_conducted', 'outputs_achieved', 'challenges',
            'lessons_learned', 'next_steps', 'budget_utilized',
            'budget_variance_explanation', 'progress_percentage',
            'supporting_documents', 'photos'
        ]
        widgets = {
            'reporting_period_start': forms.DateInput(attrs={'type': 'date'}),
            'reporting_period_end': forms.DateInput(attrs={'type': 'date'}),
            'activities_conducted': forms.Textarea(attrs={'rows': 3}),
            'outputs_achieved': forms.Textarea(attrs={'rows': 3}),
            'challenges': forms.Textarea(attrs={'rows': 2}),
            'lessons_learned': forms.Textarea(attrs={'rows': 2}),
            'next_steps': forms.Textarea(attrs={'rows': 2}),
            'budget_variance_explanation': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
