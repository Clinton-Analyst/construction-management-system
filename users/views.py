from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CustomUser
from .forms import CustomUserForm
from .decorators import role_required
from projects.models import Project, Task
from inventory.models import Material
from procurement.models import PurchaseOrder
from finance.models import Invoice
from reports.models import Inspection

@login_required
def dashboard(request):
    role = request.user.role
    context = {'role': role}
    if role == CustomUser.Roles.ADMIN:
        context.update({
            'users': CustomUser.objects.count(),
            'projects': Project.objects.count(),
            'tasks': Task.objects.count(),
            'recent_projects': Project.objects.select_related('manager').order_by('-pk')[:5],
        })
    elif role == CustomUser.Roles.PROJECT_MANAGER:
        projects = Project.objects.filter(manager=request.user)
        context.update({
            'projects': projects.order_by('-pk')[:5],
            'total': projects.count(),
            'active': projects.filter(status='ACTIVE').count(),
            'completed': projects.filter(status='DONE').count(),
        })
    elif role == CustomUser.Roles.SITE_MANAGER:
        tasks = Task.objects.filter(assigned_to=request.user)
        context.update({
            'tasks': tasks.select_related('project').order_by('due_date', '-pk')[:5],
            'total': tasks.count(),
            'active': tasks.filter(status='PROG').count(),
            'completed': tasks.filter(status='DONE').count(),
        })
    elif role == CustomUser.Roles.CLERK:
        inspections = Inspection.objects.filter(inspector=request.user)
        context.update({
            'inspections': inspections.select_related('project').order_by('-date', '-pk')[:5],
            'total': inspections.count(),
            'active': inspections.filter(result='WARN').count(),
            'completed': inspections.filter(result='PASS').count(),
        })
    elif role == CustomUser.Roles.STOREKEEPER:
        materials = Material.objects.all()
        context.update({
            'materials': materials.order_by('name')[:5],
            'total': materials.count(),
            'active': materials.filter(current_stock__lte=0).count(),
            'completed': materials.filter(current_stock__gt=0).count(),
        })
    elif role == CustomUser.Roles.ACCOUNTANT:
        invoices = Invoice.objects.all()
        context.update({
            'invoices': invoices.select_related('project').order_by('due_date')[:5],
            'total': invoices.count(),
            'active': invoices.filter(status='PEND').count(),
            'completed': invoices.filter(status='OVER').count(),
        })
    elif role == CustomUser.Roles.PROCUREMENT:
        pos = PurchaseOrder.objects.all()
        context.update({
            'pos': pos.select_related('supplier', 'project').order_by('-created_at')[:5],
            'total': pos.count(),
            'active': pos.filter(status='DRAFT').count(),
            'completed': pos.filter(status='RECV').count(),
        })
    elif role == CustomUser.Roles.INTERN:
        projects = Project.objects.all()
        context.update({
            'projects': projects.order_by('-pk')[:5],
            'total': projects.count(),
            'active': projects.filter(status='ACTIVE').count(),
            'completed': projects.filter(status='DONE').count(),
        })
    return render(request, 'dashboard.html', context)

@login_required
@role_required([CustomUser.Roles.ADMIN])
def user_list(request):
    return render(request, 'users/user_list.html', {'users': CustomUser.objects.all()})

@login_required
@role_required([CustomUser.Roles.ADMIN])
def user_create(request):
    form = CustomUserForm(request.POST if request.method == 'POST' else None)
    if form.is_valid():
        form.save()
        messages.success(request, "User created.")
        return redirect('user_list')
    return render(request, 'users/user_form.html', {'form': form})
