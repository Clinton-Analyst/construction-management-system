from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from users.models import CustomUser
from users.decorators import role_required
from .models import Inspection
from .forms import InspectionForm

@login_required
@role_required([CustomUser.Roles.ADMIN, CustomUser.Roles.CLERK,
                CustomUser.Roles.PROJECT_MANAGER, CustomUser.Roles.SITE_MANAGER])
def inspection_list(request):
    return render(request, 'reports/inspection_list.html',
                  {'inspections': Inspection.objects.select_related('project')})

@login_required
@role_required([CustomUser.Roles.CLERK, CustomUser.Roles.ADMIN])
def inspection_create(request):
    form = InspectionForm(request.POST if request.method == 'POST' else None)
    if form.is_valid():
        insp = form.save(commit=False)
        insp.inspector = request.user
        insp.save()
        messages.success(request, "Inspection recorded.")
        return redirect('inspection_list')
    return render(request, 'reports/inspection_form.html', {'form': form})
