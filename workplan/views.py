from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import FiscalYear, ResultFramework, Indicator, Activity, AnnualWorkplan
from .forms import FiscalYearForm, ResultFrameworkForm, IndicatorForm, ActivityForm, AnnualWorkplanForm
from django.contrib import messages
from django.utils import timezone
from core.utils import log_action

# --- Fiscal Year Views ---
@login_required
def fiscal_year_list(request):
    fiscal_years = FiscalYear.objects.all()
    return render(request, 'workplan/fiscal_year_list.html', {'fiscal_years': fiscal_years})

@login_required
def fiscal_year_create(request):
    if request.method == 'POST':
        form = FiscalYearForm(request.POST)
        if form.is_valid():
            fy = form.save()
            log_action(request.user, 'create', 'FiscalYear', fy.id, changes=form.cleaned_data)
            messages.success(request, 'Fiscal Year created successfully.')
            return redirect('workplan:fiscal_year_list')
    else:
        form = FiscalYearForm()
    return render(request, 'workplan/form.html', {'form': form, 'title': 'Create Fiscal Year'})

@login_required
def fiscal_year_update(request, pk):
    fy = get_object_or_404(FiscalYear, pk=pk)
    if request.method == 'POST':
        form = FiscalYearForm(request.POST, instance=fy)
        if form.is_valid():
            form.save()
            log_action(request.user, 'update', 'FiscalYear', fy.id, changes=form.cleaned_data)
            messages.success(request, 'Fiscal Year updated successfully.')
            return redirect('workplan:fiscal_year_list')
    else:
        form = FiscalYearForm(instance=fy)
    return render(request, 'workplan/form.html', {'form': form, 'title': 'Update Fiscal Year'})

@login_required
def fiscal_year_detail(request, pk):
    fy = get_object_or_404(FiscalYear, pk=pk)
    return render(request, 'workplan/fiscal_year_detail.html', {'fy': fy})

# --- Result Framework Views ---
@login_required
def results_framework_list(request):
    frameworks = ResultFramework.objects.all()
    return render(request, 'workplan/results_framework_list.html', {'frameworks': frameworks})

@login_required
def results_framework_create(request):
    if request.method == 'POST':
        form = ResultFrameworkForm(request.POST)
        if form.is_valid():
            rf = form.save()
            log_action(request.user, 'create', 'ResultFramework', rf.id, changes=form.cleaned_data)
            messages.success(request, 'Result Framework entry created.')
            return redirect('workplan:results_framework_list')
    else:
        form = ResultFrameworkForm()
    return render(request, 'workplan/form.html', {'form': form, 'title': 'Create Result Framework Entry'})

@login_required
def results_framework_update(request, pk):
    rf = get_object_or_404(ResultFramework, pk=pk)
    if request.method == 'POST':
        form = ResultFrameworkForm(request.POST, instance=rf)
        if form.is_valid():
            form.save()
            log_action(request.user, 'update', 'ResultFramework', rf.id, changes=form.cleaned_data)
            messages.success(request, 'Result Framework entry updated.')
            return redirect('workplan:results_framework_list')
    else:
        form = ResultFrameworkForm(instance=rf)
    return render(request, 'workplan/form.html', {'form': form, 'title': 'Update Result Framework Entry'})

@login_required
def results_framework_detail(request, pk):
    rf = get_object_or_404(ResultFramework, pk=pk)
    indicators = rf.indicators.all()
    activities = rf.activities.all()
    children = rf.children.all()
    return render(request, 'workplan/results_framework_detail.html', {
        'rf': rf, 
        'indicators': indicators, 
        'activities': activities,
        'children': children
    })

# --- Indicator Views ---
@login_required
def indicator_list(request):
    indicators = Indicator.objects.all()
    return render(request, 'workplan/indicator_list.html', {'indicators': indicators})

@login_required
def indicator_create(request):
    if request.method == 'POST':
        form = IndicatorForm(request.POST)
        if form.is_valid():
            indicator = form.save()
            log_action(request.user, 'create', 'Indicator', indicator.id, changes=form.cleaned_data)
            messages.success(request, 'Indicator created successfully.')
            return redirect('workplan:indicator_list')
    else:
        form = IndicatorForm()
    return render(request, 'workplan/form.html', {'form': form, 'title': 'Create Indicator'})

@login_required
def indicator_update(request, pk):
    ind = get_object_or_404(Indicator, pk=pk)
    if request.method == 'POST':
        form = IndicatorForm(request.POST, instance=ind)
        if form.is_valid():
            form.save()
            log_action(request.user, 'update', 'Indicator', ind.id, changes=form.cleaned_data)
            messages.success(request, 'Indicator updated successfully.')
            return redirect('workplan:indicator_list')
    else:
        form = IndicatorForm(instance=ind)
    return render(request, 'workplan/form.html', {'form': form, 'title': 'Update Indicator'})

@login_required
def indicator_detail(request, pk):
    indicator = get_object_or_404(Indicator, pk=pk)
    data_entries = indicator.data_entries.all().order_by('-period_end_date')
    return render(request, 'workplan/indicator_detail.html', {
        'indicator': indicator,
        'data_entries': data_entries
    })

# --- Activity Views ---
@login_required
def activity_list(request):
    activities = Activity.objects.all()
    return render(request, 'workplan/activity_list.html', {'activities': activities})

@login_required
def activity_create(request):
    if request.method == 'POST':
        form = ActivityForm(request.POST)
        if form.is_valid():
            activity = form.save()
            log_action(request.user, 'create', 'Activity', activity.id, changes=form.cleaned_data)
            messages.success(request, 'Activity created successfully.')
            return redirect('workplan:activity_list')
    else:
        form = ActivityForm()
    return render(request, 'workplan/form.html', {'form': form, 'title': 'Create Activity'})

@login_required
def activity_update(request, pk):
    act = get_object_or_404(Activity, pk=pk)
    if request.method == 'POST':
        form = ActivityForm(request.POST, instance=act)
        if form.is_valid():
            form.save()
            log_action(request.user, 'update', 'Activity', act.id, changes=form.cleaned_data)
            messages.success(request, 'Activity updated successfully.')
            return redirect('workplan:activity_list')
    else:
        form = ActivityForm(instance=act)
    return render(request, 'workplan/form.html', {'form': form, 'title': 'Update Activity'})

@login_required
def activity_detail(request, pk):
    activity = get_object_or_404(Activity, pk=pk)
    reports = activity.reports.all().order_by('-reporting_period_end')
    return render(request, 'workplan/activity_detail.html', {
        'activity': activity,
        'reports': reports
    })

# --- Workplan Views ---
@login_required
def workplan_list(request):
    workplans = AnnualWorkplan.objects.all()
    return render(request, 'workplan/workplan_list.html', {'workplans': workplans})

@login_required
def workplan_create(request):
    if request.method == 'POST':
        form = AnnualWorkplanForm(request.POST)
        if form.is_valid():
            workplan = form.save()
            log_action(request.user, 'create', 'AnnualWorkplan', workplan.id, changes=form.cleaned_data)
            messages.success(request, 'Annual Workplan created successfully.')
            return redirect('workplan:workplan_list')
    else:
        form = AnnualWorkplanForm()
    return render(request, 'workplan/form.html', {'form': form, 'title': 'Create Annual Workplan'})

@login_required
def workplan_update(request, pk):
    wp = get_object_or_404(AnnualWorkplan, pk=pk)
    if request.method == 'POST':
        form = AnnualWorkplanForm(request.POST, instance=wp)
        if form.is_valid():
            form.save()
            log_action(request.user, 'update', 'AnnualWorkplan', wp.id, changes=form.cleaned_data)
            messages.success(request, 'Annual Workplan updated.')
            return redirect('workplan:workplan_list')
    else:
        form = AnnualWorkplanForm(instance=wp)
    return render(request, 'workplan/form.html', {'form': form, 'title': 'Update Annual Workplan'})

@login_required
def workplan_detail(request, pk):
    workplan = get_object_or_404(AnnualWorkplan, pk=pk)
    # Get all result framework entries for this fiscal year
    framework_entries = ResultFramework.objects.filter(fiscal_year=workplan.fiscal_year)
    return render(request, 'workplan/workplan_detail.html', {
        'workplan': workplan,
        'framework_entries': framework_entries
    })

@login_required
def workplan_submit(request, pk):
    workplan = get_object_or_404(AnnualWorkplan, pk=pk)
    if workplan.status != 'draft':
        messages.error(request, 'Only draft workplans can be submitted.')
        return redirect('workplan:workplan_detail', pk=pk)
    
    workplan.status = 'submitted'
    workplan.submitted_by = request.user
    workplan.save()
    log_action(request.user, 'update', 'AnnualWorkplan', workplan.id, changes={'status': 'submitted'})
    messages.success(request, 'Workplan submitted for review.')
    return redirect('workplan:workplan_detail', pk=pk)

@login_required
def workplan_review(request, pk):
    workplan = get_object_or_404(AnnualWorkplan, pk=pk)
    if request.user.role not in ['reviewer_level1', 'reviewer_level2', 'reviewer_level3', 'administrator', 'super_administrator'] and not request.user.is_superuser:
        messages.error(request, 'You do not have permission to review workplans.')
        return redirect('workplan:workplan_detail', pk=pk)
    
    if request.method == 'POST':
        action = request.POST.get('action')
        comments = request.POST.get('comments', '')
        
        if action == 'review':
            workplan.status = 'under_review'
            workplan.reviewed_by = request.user
            workplan.review_comments = comments
            messages.success(request, 'Workplan marked as under review.')
        elif action == 'approve':
            if request.user.role in ['reviewer_level3', 'administrator', 'super_administrator'] or request.user.is_superuser:
                workplan.status = 'approved'
                workplan.approved_by = request.user
                workplan.approval_date = timezone.now()
                workplan.review_comments = comments
                messages.success(request, 'Workplan approved successfully.')
            else:
                messages.error(request, 'Only high-level reviewers can approve workplans.')
                return redirect('workplan:workplan_detail', pk=pk)
        elif action == 'reject':
            workplan.status = 'rejected'
            workplan.review_comments = comments
            messages.warning(request, 'Workplan rejected.')
            
        workplan.save()
        log_action(request.user, 'update', 'AnnualWorkplan', workplan.id, changes={'status': workplan.status, 'comments': comments})
        return redirect('workplan:workplan_detail', pk=pk)
    
    return render(request, 'workplan/workplan_review.html', {'workplan': workplan})
