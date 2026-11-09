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
        })
    elif role == CustomUser.Roles.PROJECT_MANAGER:
        context['projects'] = Project.objects.filter(manager=request.user)
    elif role == CustomUser.Roles.SITE_MANAGER:
        context['tasks'] = Task.objects.filter(assigned_to=request.user)
    elif role == CustomUser.Roles.CLERK:
        context['inspections'] = Inspection.objects.filter(inspector=request.user)
    elif role == CustomUser.Roles.STOREKEEPER:
        context['materials'] = Material.objects.all()
    elif role == CustomUser.Roles.ACCOUNTANT:
        context['invoices'] = Invoice.objects.all()
    elif role == CustomUser.Roles.PROCUREMENT:
        context['pos'] = PurchaseOrder.objects.all()
    elif role == CustomUser.Roles.INTERN:
        context['projects'] = Project.objects.all()[:5]
    return render(request, 'dashboard.html', context)

@login_required
@role_required([CustomUser.Roles.ADMIN])
def user_list(request):
    return render(request, 'users/user_list.html', {'users': CustomUser.objects.all()})

@login_required
@role_required([CustomUser.Roles.ADMIN])
def user_create(request):
    form = CustomUserForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "User created.")
        return redirect('user_list')
    return render(request, 'users/user_form.html', {'form': form})
