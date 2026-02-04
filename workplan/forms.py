from django import forms
from .models import FiscalYear, ResultFramework, Indicator, Activity, AnnualWorkplan

class FiscalYearForm(forms.ModelForm):
    class Meta:
        model = FiscalYear
        fields = ['name', 'start_date', 'end_date', 'is_current']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-check-input'})

class ResultFrameworkForm(forms.ModelForm):
    class Meta:
        model = ResultFramework
        fields = ['fiscal_year', 'level', 'code', 'description', 'parent']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

class IndicatorForm(forms.ModelForm):
    class Meta:
        model = Indicator
        fields = [
            'result_framework', 'code', 'name', 'definition', 
            'data_type', 'unit_of_measure', 'baseline_value', 
            'baseline_year', 'annual_target', 'reporting_frequency', 
            'data_source', 'responsible_person', 'is_active'
        ]
        widgets = {
            'definition': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-check-input'})

class ActivityForm(forms.ModelForm):
    class Meta:
        model = Activity
        fields = [
            'result_framework', 'code', 'name', 'description', 
            'start_date', 'end_date', 'budget_allocated', 
            'responsible_person', 'status'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

class AnnualWorkplanForm(forms.ModelForm):
    class Meta:
        model = AnnualWorkplan
        fields = ['fiscal_year', 'title', 'description', 'total_budget']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
