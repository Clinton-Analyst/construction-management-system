from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from users.models import CustomUser
from users.decorators import role_required
from .models import PurchaseOrder
from .forms import PurchaseOrderForm

@login_required
@role_required([CustomUser.Roles.ADMIN, CustomUser.Roles.PROCUREMENT,
                CustomUser.Roles.PROJECT_MANAGER, CustomUser.Roles.ACCOUNTANT])
def po_list(request):
    return render(request, 'procurement/po_list.html',
                  {'pos': PurchaseOrder.objects.select_related('supplier', 'project')})

@login_required
@role_required([CustomUser.Roles.PROCUREMENT, CustomUser.Roles.ADMIN])
def po_create(request):
    form = PurchaseOrderForm(request.POST if request.method == 'POST' else None)
    if form.is_valid():
        po = form.save(commit=False)
        po.created_by = request.user
        po.save()
        messages.success(request, "Purchase order created.")
        return redirect('po_list')
    return render(request, 'procurement/po_form.html', {'form': form})
