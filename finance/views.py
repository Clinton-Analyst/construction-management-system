from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from users.models import CustomUser
from users.decorators import role_required
from .models import Invoice
from .forms import InvoiceForm

@login_required
@role_required([CustomUser.Roles.ADMIN, CustomUser.Roles.ACCOUNTANT,
                CustomUser.Roles.PROJECT_MANAGER])
def invoice_list(request):
    return render(request, 'finance/invoice_list.html',
                  {'invoices': Invoice.objects.select_related('project')})

@login_required
@role_required([CustomUser.Roles.ACCOUNTANT, CustomUser.Roles.ADMIN])
def invoice_create(request):
    form = InvoiceForm(request.POST if request.method == 'POST' else None)
    if form.is_valid():
        inv = form.save(commit=False)
        inv.recorded_by = request.user
        inv.save()
        messages.success(request, "Invoice recorded.")
        return redirect('invoice_list')
    return render(request, 'finance/invoice_form.html', {'form': form})
