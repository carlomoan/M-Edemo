from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Program, Project, Stakeholder
from .forms import ProgramForm, ProjectForm, StakeholderForm
from core.utils import log_action

# Program Views
@login_required
def program_list(request):
    programs = Program.objects.all().order_by('code')
    return render(request, 'projects/program_list.html', {'programs': programs})

@login_required
def program_create(request):
    if request.method == 'POST':
        form = ProgramForm(request.POST)
        if form.is_valid():
            program = form.save()
            log_action(request.user, 'create', 'Program', program.id, changes=form.cleaned_data)
            messages.success(request, f'Program {program.name} created successfully.')
            return redirect('projects:program_list')
    else:
        form = ProgramForm()
    return render(request, 'projects/program_form.html', {'form': form, 'title': 'Create Program'})

@login_required
def program_update(request, pk):
    program = get_object_or_404(Program, pk=pk)
    if request.method == 'POST':
        form = ProgramForm(request.POST, instance=program)
        if form.is_valid():
            form.save()
            log_action(request.user, 'update', 'Program', program.id, changes=form.cleaned_data)
            messages.success(request, f'Program {program.name} updated successfully.')
            return redirect('projects:program_list')
    else:
        form = ProgramForm(instance=program)
    return render(request, 'projects/program_form.html', {'form': form, 'title': 'Update Program'})

# Project Views
@login_required
def project_list(request):
    projects = Project.objects.select_related('program', 'manager').all().order_by('code')
    return render(request, 'projects/project_list.html', {'projects': projects})

@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'projects/project_detail.html', {'project': project})

@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save()
            log_action(request.user, 'create', 'Project', project.id, changes=form.cleaned_data)
            messages.success(request, f'Project {project.name} created successfully.')
            return redirect('projects:project_list')
    else:
        form = ProjectForm()
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Create Project'})

@login_required
def project_update(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            log_action(request.user, 'update', 'Project', project.id, changes=form.cleaned_data)
            messages.success(request, f'Project {project.name} updated successfully.')
            return redirect('projects:project_list')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Update Project'})

# Stakeholder Views
@login_required
def stakeholder_list(request):
    stakeholders = Stakeholder.objects.all().order_by('name')
    return render(request, 'projects/stakeholder_list.html', {'stakeholders': stakeholders})

@login_required
def stakeholder_create(request):
    if request.method == 'POST':
        form = StakeholderForm(request.POST)
        if form.is_valid():
            stakeholder = form.save()
            log_action(request.user, 'create', 'Stakeholder', stakeholder.id, changes=form.cleaned_data)
            messages.success(request, f'Stakeholder {stakeholder.name} created successfully.')
            return redirect('projects:stakeholder_list')
    else:
        form = StakeholderForm()
    return render(request, 'projects/stakeholder_form.html', {'form': form, 'title': 'Create Stakeholder'})

@login_required
def stakeholder_update(request, pk):
    stakeholder = get_object_or_404(Stakeholder, pk=pk)
    if request.method == 'POST':
        form = StakeholderForm(request.POST, instance=stakeholder)
        if form.is_valid():
            form.save()
            log_action(request.user, 'update', 'Stakeholder', stakeholder.id, changes=form.cleaned_data)
            messages.success(request, f'Stakeholder {stakeholder.name} updated successfully.')
            return redirect('projects:stakeholder_list')
    else:
        form = StakeholderForm(instance=stakeholder)
    return render(request, 'projects/stakeholder_form.html', {'form': form, 'title': 'Update Stakeholder'})
