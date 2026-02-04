import os
import django
from django.utils import timezone
from datetime import date, timedelta

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'afdp_mis.settings')
django.setup()

from core.models import User
from workplan.models import FiscalYear, ResultFramework, Indicator, Activity, AnnualWorkplan
from datacollection.models import DataCollectionForm

def populate():
    print("Starting data population...")
    
    # 1. Get or Create Superuser
    admin_user, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@example.com',
            'role': 'super_administrator',
            'is_staff': True,
            'is_superuser': True
        }
    )
    if created:
        admin_user.set_password('admin123')
        admin_user.save()
        print(f"Created superuser: {admin_user.username}")

    # 2. Fiscal Year
    fy, _ = FiscalYear.objects.get_or_create(
        name="FY 2024/2025",
        defaults={
            'start_date': date(2024, 7, 1),
            'end_date': date(2025, 6, 30),
            'is_current': True,
            'created_by': admin_user
        }
    )
    print(f"Fiscal Year: {fy.name}")

    # 3. Result Framework (Impact -> Outcome -> Output)
    impact, _ = ResultFramework.objects.get_or_create(
        code="IM1",
        fiscal_year=fy,
        defaults={
            'level': 'impact',
            'description': 'Improved food security and nutrition for rural households.',
            'created_by': admin_user
        }
    )
    
    outcome, _ = ResultFramework.objects.get_or_create(
        code="OC1.1",
        fiscal_year=fy,
        parent=impact,
        defaults={
            'level': 'outcome',
            'description': 'Increased agricultural productivity of smallholder farmers.',
            'created_by': admin_user
        }
    )
    
    output, _ = ResultFramework.objects.get_or_create(
        code="OP1.1.1",
        fiscal_year=fy,
        parent=outcome,
        defaults={
            'level': 'output',
            'description': 'High-quality seeds and fertilizers distributed to 5,000 farmers.',
            'created_by': admin_user
        }
    )
    print("Created Results Framework hierarchy (Impact -> Outcome -> Output)")

    # 4. Indicators
    ind1, _ = Indicator.objects.get_or_create(
        code="IND-001",
        result_framework=output,
        defaults={
            'name': 'Number of farmers receiving input packages',
            'definition': 'Count of individual farmers who received the full package of seeds and fertilizer.',
            'data_type': 'quantitative',
            'unit_of_measure': 'Farmers',
            'baseline_value': 0,
            'baseline_year': 2023,
            'annual_target': 5000,
            'reporting_frequency': 'quarterly',
            'data_source': 'Distribution Logs',
            'responsible_person': admin_user,
            'created_by': admin_user
        }
    )
    print(f"Created Indicator: {ind1.code}")

    # 5. Activity
    act1, _ = Activity.objects.get_or_create(
        code="ACT-001",
        result_framework=output,
        defaults={
            'name': 'Procurement and distribution of climate-resilient maize seeds',
            'description': 'Procuring 50 tons of hybrid maize seeds and distributing them across 5 districts.',
            'start_date': date(2024, 8, 1),
            'end_date': date(2024, 10, 31),
            'budget_allocated': 250000.00,
            'budget_spent': 0,
            'status': 'ongoing',
            'responsible_person': admin_user,
            'created_by': admin_user
        }
    )
    print(f"Created Activity: {act1.code}")

    # 6. Annual Workplan
    wp, _ = AnnualWorkplan.objects.get_or_create(
        fiscal_year=fy,
        title="National Agricultural Enhancement Program Workplan",
        defaults={
            'description': 'Consolidated workplan for the 2024/2025 agricultural season.',
            'total_budget': 1500000.00,
            'status': 'draft',
            'created_at': timezone.now()
        }
    )
    print(f"Created Workplan: {wp.title}")

    # 7. Data Collection Form
    form, _ = DataCollectionForm.objects.get_or_create(
        name="Quarterly Input Distribution Form",
        defaults={
            'form_type': 'indicator',
            'indicator': ind1,
            'description': 'Form for field officers to report on seed distribution progress.',
            'form_structure': [
                {'name': 'district', 'label': 'District', 'type': 'text', 'required': True},
                {'name': 'farmers_count', 'label': 'Number of Farmers', 'type': 'number', 'required': True},
                {'name': 'remarks', 'label': 'Field Remarks', 'type': 'textarea', 'required': False}
            ],
            'is_active': True,
            'created_by': admin_user
        }
    )
    print(f"Created Digital Form: {form.name}")

    print("\nData population completed successfully!")

if __name__ == "__main__":
    populate()
