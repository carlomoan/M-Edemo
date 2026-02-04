from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import DataCollectionForm, IndicatorData, ActivityReport, DataImportLog
from .forms import DataCollectionFormForm, IndicatorDataForm, ActivityReportForm
from django.contrib import messages
from django.utils import timezone
from django.http import HttpResponse
import openpyxl
from openpyxl.styles import Font
import json
from core.utils import log_action
from workplan.models import Indicator, ResultFramework

# --- Digital Form Views ---

@login_required
def form_list(request):
    forms = DataCollectionForm.objects.filter(is_active=True)
    return render(request, 'datacollection/form_list.html', {'forms': forms})

@login_required
def form_create(request):
    if request.user.role not in ['administrator', 'super_administrator'] and not request.user.is_superuser:
        messages.error(request, 'You do not have permission to create forms.')
        return redirect('datacollection:form_list')
    if request.method == 'POST':
        form = DataCollectionFormForm(request.POST)
        if form.is_valid():
            form_obj = form.save(commit=False)
            form_obj.created_by = request.user
            form_obj.save()
            log_action(request.user, 'create', 'DataCollectionForm', form_obj.id, changes=form.cleaned_data)
            messages.success(request, 'Data collection form created successfully.')
            return redirect('datacollection:form_list')
    else:
        form = DataCollectionFormForm()
    return render(request, 'datacollection/form.html', {'form': form, 'title': 'Create Data Collection Form'})

@login_required
def form_update(request, pk):
    form_obj = get_object_or_404(DataCollectionForm, pk=pk)
    if request.user.role not in ['administrator', 'super_administrator'] and not request.user.is_superuser:
        messages.error(request, 'You do not have permission to update forms.')
        return redirect('datacollection:form_list')
    if request.method == 'POST':
        form = DataCollectionFormForm(request.POST, instance=form_obj)
        if form.is_valid():
            form.save()
            log_action(request.user, 'update', 'DataCollectionForm', form_obj.id, changes=form.cleaned_data)
            messages.success(request, 'Data collection form updated successfully.')
            return redirect('datacollection:form_list')
    else:
        form = DataCollectionFormForm(instance=form_obj)
    return render(request, 'datacollection/form.html', {'form': form, 'title': 'Update Data Collection Form'})

@login_required
def form_detail(request, pk):
    form_obj = get_object_or_404(DataCollectionForm, pk=pk)
    return render(request, 'datacollection/form_detail.html', {'form_obj': form_obj})

@login_required
def form_render(request, pk):
    form_obj = get_object_or_404(DataCollectionForm, pk=pk, is_active=True)
    
    if request.method == 'POST':
        # Simple implementation: capture all POST data except CSRF
        submission_data = {}
        for key, value in request.POST.items():
            if key != 'csrfmiddlewaretoken':
                submission_data[key] = value
        
        # Determine how to save based on form_type
        if form_obj.form_type == 'indicator' and form_obj.indicator:
            # Create IndicatorData entry
            entry = IndicatorData.objects.create(
                indicator=form_obj.indicator,
                reporting_period='quarterly', # Defaulting for now
                period_start_date=timezone.now().date(),
                period_end_date=timezone.now().date(),
                value=submission_data.get('value') if submission_data.get('value') else None,
                disaggregated_data=submission_data,
                narrative=f"Data submitted via digital form: {form_obj.name}",
                submitted_by=request.user,
                submitted_at=timezone.now(),
                status='submitted'
            )
            log_action(request.user, 'create', 'IndicatorData', entry.id, changes={'source': 'digital_form', 'form_id': form_obj.id})
            messages.success(request, f'Data for {form_obj.name} submitted successfully.')
            return redirect('datacollection:indicator_data_list')
        
        elif form_obj.form_type == 'activity':
            # This would normally link to an activity, but if generic:
            messages.info(request, 'Generic activity form submission received (logic pending specific activity linkage).')
            return redirect('datacollection:form_list')
        
        else:
            messages.success(request, f'Submission for {form_obj.name} received.')
            return redirect('datacollection:form_list')

    return render(request, 'datacollection/form_render.html', {
        'form_obj': form_obj,
        'title': form_obj.name
    })

# --- Indicator Data Views ---

@login_required
def indicator_data_list(request):
    data_entries = IndicatorData.objects.all()
    if request.user.role not in ['administrator', 'super_administrator'] and not request.user.is_superuser:
        data_entries = data_entries.filter(submitted_by=request.user)
    return render(request, 'datacollection/indicator_data_list.html', {'data_entries': data_entries})

@login_required
def indicator_data_create(request):
    if request.method == 'POST':
        form = IndicatorDataForm(request.POST, request.FILES)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.submitted_by = request.user
            entry.submitted_at = timezone.now()
            entry.status = 'submitted'
            entry.save()
            log_action(request.user, 'create', 'IndicatorData', entry.id, changes=form.cleaned_data)
            messages.success(request, 'Indicator data submitted for review.')
            return redirect('datacollection:indicator_data_list')
    else:
        form = IndicatorDataForm()
    return render(request, 'datacollection/form.html', {'form': form, 'title': 'Submit Indicator Data'})

@login_required
def indicator_data_update(request, pk):
    entry = get_object_or_404(IndicatorData, pk=pk)
    if entry.status != 'draft' and not request.user.is_superuser:
        messages.error(request, 'Only draft submissions can be updated.')
        return redirect('datacollection:indicator_data_list')
    if request.method == 'POST':
        form = IndicatorDataForm(request.POST, request.FILES, instance=entry)
        if form.is_valid():
            form.save()
            log_action(request.user, 'update', 'IndicatorData', entry.id, changes=form.cleaned_data)
            messages.success(request, 'Indicator data updated.')
            return redirect('datacollection:indicator_data_list')
    else:
        form = IndicatorDataForm(instance=entry)
    return render(request, 'datacollection/form.html', {'form': form, 'title': 'Update Indicator Data'})

@login_required
def indicator_data_detail(request, pk):
    entry = get_object_or_404(IndicatorData, pk=pk)
    return render(request, 'datacollection/indicator_data_detail.html', {'entry': entry})

# --- Activity Report Views ---

@login_required
def activity_report_list(request):
    reports = ActivityReport.objects.all()
    if request.user.role not in ['administrator', 'super_administrator'] and not request.user.is_superuser:
        reports = reports.filter(submitted_by=request.user)
    return render(request, 'datacollection/activity_report_list.html', {'reports': reports})

@login_required
def activity_report_create(request):
    if request.method == 'POST':
        form = ActivityReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            report.submitted_by = request.user
            report.submitted_at = timezone.now()
            report.status = 'submitted'
            report.save()
            log_action(request.user, 'create', 'ActivityReport', report.id, changes=form.cleaned_data)
            messages.success(request, 'Activity report submitted for review.')
            return redirect('datacollection:activity_report_list')
    else:
        form = ActivityReportForm()
    return render(request, 'datacollection/form.html', {'form': form, 'title': 'Submit Activity Report'})

@login_required
def activity_report_update(request, pk):
    report = get_object_or_404(ActivityReport, pk=pk)
    if report.status != 'draft' and not request.user.is_superuser:
        messages.error(request, 'Only draft reports can be updated.')
        return redirect('datacollection:activity_report_list')
    if request.method == 'POST':
        form = ActivityReportForm(request.POST, request.FILES, instance=report)
        if form.is_valid():
            form.save()
            log_action(request.user, 'update', 'ActivityReport', report.id, changes=form.cleaned_data)
            messages.success(request, 'Activity report updated.')
            return redirect('datacollection:activity_report_list')
    else:
        form = ActivityReportForm(instance=report)
    return render(request, 'datacollection/form.html', {'form': form, 'title': 'Update Activity Report'})

@login_required
def activity_report_detail(request, pk):
    report = get_object_or_404(ActivityReport, pk=pk)
    return render(request, 'datacollection/activity_report_detail.html', {'report': report})

@login_required
def activity_report_approve(request, pk):
    report = get_object_or_404(ActivityReport, pk=pk)
    if request.user.role not in ['reviewer_level1', 'reviewer_level2', 'reviewer_level3', 'administrator', 'super_administrator'] and not request.user.is_superuser:
        messages.error(request, 'You do not have permission to review activity reports.')
        return redirect('datacollection:activity_report_list')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        comments = request.POST.get('comments', '')
        
        if action == 'approve':
            report.status = 'approved'
            report.reviewed_by = request.user
            report.reviewed_at = timezone.now()
            report.review_comments = comments
            report.save()
            log_action(request.user, 'approve', 'ActivityReport', report.id, changes={'status': 'approved', 'comments': comments})
            messages.success(request, 'Activity report approved.')
        elif action == 'reject':
            report.status = 'rejected'
            report.reviewed_by = request.user
            report.reviewed_at = timezone.now()
            report.review_comments = comments
            report.save()
            log_action(request.user, 'reject', 'ActivityReport', report.id, changes={'status': 'rejected', 'comments': comments})
            messages.warning(request, 'Activity report rejected.')
            
        return redirect('datacollection:review_list')
    
    return render(request, 'datacollection/activity_report_review.html', {'report': report})

# --- Review Workflow Views ---

@login_required
def review_list(request):
    if request.user.role == 'reviewer_level1':
        submissions = IndicatorData.objects.filter(status='submitted')
        reports = ActivityReport.objects.filter(status='submitted')
    elif request.user.role in ['reviewer_level2', 'reviewer_level3', 'administrator', 'super_administrator'] or request.user.is_superuser:
        submissions = IndicatorData.objects.filter(status__startswith='review_level')
        reports = ActivityReport.objects.filter(status='under_review')
    else:
        submissions = IndicatorData.objects.none()
        reports = ActivityReport.objects.none()
    
    return render(request, 'datacollection/review_list.html', {
        'submissions': submissions,
        'reports': reports
    })

@login_required
def approve_submission(request, pk):
    submission = get_object_or_404(IndicatorData, pk=pk)
    
    if request.user.role == 'reviewer_level1' and submission.status == 'submitted':
        submission.status = 'review_level1'
        submission.reviewed_by_level1 = request.user
        submission.reviewed_at_level1 = timezone.now()
        log_action(request.user, 'review', 'IndicatorData', submission.id, changes={'status': 'review_level1'})
        messages.success(request, 'Level 1 Review completed.')
    elif request.user.role == 'reviewer_level2' and submission.status == 'review_level1':
        submission.status = 'review_level2'
        submission.reviewed_by_level2 = request.user
        submission.reviewed_at_level2 = timezone.now()
        log_action(request.user, 'review', 'IndicatorData', submission.id, changes={'status': 'review_level2'})
        messages.success(request, 'Level 2 Review completed.')
    elif (request.user.role in ['reviewer_level3', 'administrator', 'super_administrator'] or request.user.is_superuser) and submission.status in ['review_level1', 'review_level2']:
        submission.status = 'approved'
        submission.approved_by = request.user
        submission.approved_at = timezone.now()
        log_action(request.user, 'approve', 'IndicatorData', submission.id, changes={'status': 'approved'})
        messages.success(request, 'Final Approval completed.')
    else:
        messages.error(request, 'You do not have permission to approve this.')
        
    submission.save()
    return redirect('datacollection:review_list')

@login_required
def reject_submission(request, pk):
    submission = get_object_or_404(IndicatorData, pk=pk)
    submission.status = 'rejected'
    submission.save()
    log_action(request.user, 'reject', 'IndicatorData', submission.id, changes={'status': 'rejected'})
    messages.warning(request, 'Submission rejected.')
    return redirect('datacollection:review_list')

# --- Export and Import Views ---

@login_required
def export_indicator_data_excel(request):
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    )
    response['Content-Disposition'] = 'attachment; filename="indicator_data_report.xlsx"'

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Indicator Data"

    # Header row
    headers = ['Indicator Code', 'Indicator Name', 'Reporting Period', 'Value', 'Narrative', 'Status', 'Submitted By', 'Submitted At']
    ws.append(headers)

    # Styling headers
    for cell in ws[1]:
        cell.font = Font(bold=True)

    # Data rows
    entries = IndicatorData.objects.all()
    for entry in entries:
        ws.append([
            entry.indicator.code,
            entry.indicator.name,
            entry.get_reporting_period_display(),
            entry.value or '',
            entry.narrative or '',
            entry.get_status_display(),
            entry.submitted_by.username if entry.submitted_by else '',
            entry.submitted_at.strftime('%Y-%m-%d %H:%M:%S') if entry.submitted_at else ''
        ])

    wb.save(response)
    return response

@login_required
def import_indicators(request):
    if request.method == 'POST' and request.FILES.get('import_file'):
        excel_file = request.FILES['import_file']
        
        # Log the import attempt
        import_log = DataImportLog.objects.create(
            file_name=excel_file.name,
            file_type='xlsx',
            uploaded_file=excel_file,
            imported_by=request.user,
            status='processing'
        )
        
        try:
            wb = openpyxl.load_workbook(excel_file)
            sheet = wb.active
            
            total = 0
            success = 0
            failed = 0
            errors = []
            
            # Assuming headers: RF_Code, Indicator_Code, Name, DataType, Frequency, Target
            # Skip header row
            for row_idx, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
                if not any(row): continue
                total += 1
                rf_code, code, name, data_type, freq, target = row[:6]
                
                try:
                    rf = ResultFramework.objects.get(code=rf_code)
                    indicator, created = Indicator.objects.update_or_create(
                        code=code,
                        defaults={
                            'result_framework': rf,
                            'name': name,
                            'data_type': data_type.lower() if data_type else 'quantitative',
                            'reporting_frequency': freq.lower() if freq else 'quarterly',
                            'annual_target': target,
                            'created_by': request.user
                        }
                    )
                    success += 1
                except ResultFramework.DoesNotExist:
                    failed += 1
                    errors.append(f"Row {row_idx}: Result Framework with code {rf_code} not found.")
                except Exception as e:
                    failed += 1
                    errors.append(f"Row {row_idx}: {str(e)}")
            
            import_log.total_records = total
            import_log.successful_records = success
            import_log.failed_records = failed
            import_log.error_log = "\n".join(errors)
            import_log.status = 'completed' if failed == 0 else 'partial'
            if success == 0 and total > 0: import_log.status = 'failed'
            import_log.completed_at = timezone.now()
            import_log.save()
            
            if failed == 0:
                messages.success(request, f"Successfully imported {success} indicators.")
            else:
                messages.warning(request, f"Imported {success} indicators. {failed} failed. Check logs for details.")
                
            return redirect('datacollection:import_log_list')
            
        except Exception as e:
            import_log.status = 'failed'
            import_log.error_log = str(e)
            import_log.save()
            messages.error(request, f"Failed to process file: {str(e)}")
            return redirect('datacollection:import_log_list')
            
    return render(request, 'datacollection/import_form.html', {'title': 'Bulk Import Indicators'})

@login_required
def import_log_list(request):
    logs = DataImportLog.objects.filter(imported_by=request.user)
    return render(request, 'datacollection/import_log_list.html', {'logs': logs})

@login_required
def import_log_detail(request, pk):
    log = get_object_or_404(DataImportLog, pk=pk)
    if not request.user.is_superuser and log.imported_by != request.user:
        messages.error(request, 'You do not have permission to view this import log.')
        return redirect('datacollection:import_log_list')
    return render(request, 'datacollection/import_log_detail.html', {'log': log})
