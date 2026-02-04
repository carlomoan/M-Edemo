from django import forms
from .models import User
from datacollection.models import IndicatorData

class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(), required=False, help_text="Leave blank to keep current password")
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'role', 'phone', 'organization', 'department', 'is_active']
        
    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get("password")
        if password:
            user.set_password(password)
        if commit:
            user.save()
        return user

class DataSubmissionForm(forms.ModelForm):
    class Meta:
        model = IndicatorData
        fields = [
            'indicator', 
            'reporting_period', 
            'period_start_date',
            'period_end_date',
            'value', 
            'narrative', 
            'supporting_documents'
        ]
        widgets = {
            'period_start_date': forms.DateInput(attrs={'type': 'date'}),
            'period_end_date': forms.DateInput(attrs={'type': 'date'}),
            'narrative': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
