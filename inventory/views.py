from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from users.models import CustomUser
from users.decorators import role_required
from .models import Material, StockTransaction
from .forms import MaterialForm, StockTransactionForm

@login_required
@role_required([CustomUser.Roles.ADMIN, CustomUser.Roles.STOREKEEPER,
                CustomUser.Roles.SITE_MANAGER])
def material_list(request):
    return render(request, 'inventory/material_list.html',
                  {'materials': Material.objects.all()})

@login_required
@role_required([CustomUser.Roles.ADMIN, CustomUser.Roles.STOREKEEPER])
def material_create(request):
    form = MaterialForm(request.POST if request.method == 'POST' else None)
    if form.is_valid():
        form.save()
        messages.success(request, "Material added.")
        return redirect('material_list')
    return render(request, 'inventory/material_form.html', {'form': form})

@login_required
@role_required([CustomUser.Roles.STOREKEEPER, CustomUser.Roles.ADMIN])
def record_transaction(request):
    form = StockTransactionForm(request.POST if request.method == 'POST' else None)
    if form.is_valid():
        txn = form.save(commit=False)
        txn.recorded_by = request.user
        txn.save()
        messages.success(request, "Stock transaction recorded.")
        return redirect('material_list')
    return render(request, 'inventory/transaction_form.html', {'form': form})
