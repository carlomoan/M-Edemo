from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import User, AuditLog
from .forms import UserForm
from workplan.models import Indicator, AnnualWorkplan, Activity
from datacollection.models import IndicatorData as DataSubmission, ActivityReport
from django.db.models import Count, Sum
from django.contrib import messages
import json

from .models import AuditLog

@login_required
def audit_log_list(request):
    if request.user.role not in ['administrator', 'super_administrator'] and not request.user.is_superuser:
        messages.error(request, 'You do not have permission to view audit logs.')
        return redirect('core:dashboard')
    
    logs = AuditLog.objects.select_related('user').all()
    return render(request, 'core/audit_log_list.html', {'logs': logs})

@login_required
def dashboard(request):
    # Basic counts
    indicators_count = Indicator.objects.count()
    submissions_count = DataSubmission.objects.count()
    active_workplan = AnnualWorkplan.objects.filter(fiscal_year__is_current=True).first()
    
    # Analytics for charts
    # 1. Submissions by Status
    status_data = DataSubmission.objects.values('status').annotate(count=Count('id'))
    status_labels = [s['status'] for s in status_data]
    status_counts = [s['count'] for s in status_data]
    
    # 2. Activity Status Distribution
    activity_status_data = Activity.objects.values('status').annotate(count=Count('id'))
    activity_labels = [s['status'] for s in activity_status_data]
    activity_counts = [s['count'] for s in activity_status_data]
    
    # 3. Budget vs Spent (if workplan exists)
    budget_data = []
    if active_workplan:
        budget_data = {
            'total_budget': float(active_workplan.total_budget),
            'spent': float(Activity.objects.filter(result_framework__fiscal_year=active_workplan.fiscal_year).aggregate(Sum('budget_spent'))['budget_spent__sum'] or 0)
        }

    # 4. Indicator Performance (Top 5 indicators by achievement %)
    indicators = Indicator.objects.filter(is_active=True, annual_target__gt=0)[:5]
    perf_labels = []
    perf_values = []
    for ind in indicators:
        actual = DataSubmission.objects.filter(indicator=ind, status='approved').aggregate(Sum('value'))['value__sum'] or 0
        perf_labels.append(ind.code)
        perf_values.append(round((float(actual) / float(ind.annual_target)) * 100, 1))

    # 5. Recent Activities/Submissions
    recent_submissions = DataSubmission.objects.select_related('indicator', 'submitted_by').order_by('-created_at')[:5]
    
    # 6. Pending Tasks
    pending_reviews_count = 0
    if request.user.role == 'reviewer_level1':
        pending_reviews_count = DataSubmission.objects.filter(status='submitted').count()
        pending_reviews_count += ActivityReport.objects.filter(status='submitted').count()
    elif request.user.role in ['reviewer_level2', 'reviewer_level3', 'administrator', 'super_administrator']:
        pending_reviews_count = DataSubmission.objects.filter(status__startswith='review_level').count()
        pending_reviews_count += ActivityReport.objects.filter(status='under_review').count()

    context = {
        'indicators_count': indicators_count,
        'submissions_count': submissions_count,
        'active_workplan': active_workplan,
        'status_labels': json.dumps(status_labels),
        'status_counts': json.dumps(status_counts),
        'activity_labels': json.dumps(activity_labels),
        'activity_counts': json.dumps(activity_counts),
        'budget_data': json.dumps(budget_data),
        'perf_labels': json.dumps(perf_labels),
        'perf_values': json.dumps(perf_values),
        'recent_submissions': recent_submissions,
        'pending_reviews_count': pending_reviews_count,
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def user_list(request):
    if not request.user.is_superuser and request.user.role not in ['administrator', 'super_administrator']:
        messages.error(request, 'Access denied.')
        return redirect('core:dashboard')
    users = User.objects.all().order_by('-created_at')
    return render(request, 'core/user_list.html', {'users': users})

@login_required
def user_create(request):
    if not request.user.is_superuser and request.user.role not in ['administrator', 'super_administrator']:
        messages.error(request, 'Access denied.')
        return redirect('core:dashboard')
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'User {user.username} created successfully.')
            return redirect('core:user_list')
    else:
        form = UserForm()
    return render(request, 'core/user_form.html', {'form': form, 'title': 'Create User'})

@login_required
def user_update(request, pk):
    if not request.user.is_superuser and request.user.role not in ['administrator', 'super_administrator']:
        messages.error(request, 'Access denied.')
        return redirect('core:dashboard')
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, f'User {user.username} updated successfully.')
            return redirect('core:user_list')
    else:
        form = UserForm(instance=user)
    return render(request, 'core/user_form.html', {'form': form, 'title': 'Update User'})

@login_required
def user_delete(request, pk):
    if not request.user.is_superuser and request.user.role not in ['administrator', 'super_administrator']:
        messages.error(request, 'Access denied.')
        return redirect('core:dashboard')
    user = get_object_or_404(User, pk=pk)
    if user == request.user:
        messages.error(request, 'You cannot delete yourself.')
        return redirect('core:user_list')
    if request.method == 'POST':
        user.delete()
        messages.success(request, 'User deleted successfully.')
        return redirect('core:user_list')
    return render(request, 'core/user_confirm_delete.html', {'user_obj': user})
