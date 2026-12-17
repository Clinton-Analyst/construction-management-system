from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from users.models import CustomUser
from users.decorators import role_required
from .models import Project, Task
from .forms import ProjectForm, TaskForm

@login_required
@role_required([CustomUser.Roles.ADMIN, CustomUser.Roles.PROJECT_MANAGER,
                CustomUser.Roles.INTERN])
def project_list(request):
    return render(request, 'projects/project_list.html',
                  {'projects': Project.objects.all()})

@login_required
@role_required([CustomUser.Roles.ADMIN, CustomUser.Roles.PROJECT_MANAGER])
def project_create(request):
    form = ProjectForm(request.POST if request.method == 'POST' else None)
    if form.is_valid():
        form.save()
        messages.success(request, "Project created.")
        return redirect('project_list')
    return render(request, 'projects/project_form.html', {'form': form})

@login_required
@role_required([CustomUser.Roles.ADMIN, CustomUser.Roles.PROJECT_MANAGER,
                CustomUser.Roles.SITE_MANAGER, CustomUser.Roles.CLERK])
def task_list(request):
    return render(request, 'projects/task_list.html',
                  {'tasks': Task.objects.select_related('project')})

@login_required
@role_required([CustomUser.Roles.ADMIN, CustomUser.Roles.PROJECT_MANAGER,
                CustomUser.Roles.SITE_MANAGER])
def task_create(request):
    form = TaskForm(request.POST if request.method == 'POST' else None)
    if form.is_valid():
        form.save()
        messages.success(request, "Task created.")
        return redirect('task_list')
    return render(request, 'projects/task_form.html', {'form': form})

@login_required
@role_required([CustomUser.Roles.SITE_MANAGER, CustomUser.Roles.PROJECT_MANAGER])
def task_update_progress(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        try:
            progress = int(request.POST.get('progress', ''))
        except (TypeError, ValueError):
            progress = -1
        if not 0 <= progress <= 100:
            messages.error(request, "Progress must be a number from 0 to 100.")
            return redirect('task_list')
        task.progress = progress
        task.status = 'DONE' if task.progress == 100 else task.status
        task.save()
        messages.success(request, "Progress updated.")
        return redirect('task_list')
    return redirect('task_list')
