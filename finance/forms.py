from django import forms
from .models import Invoice

class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ['invoice_number', 'project', 'vendor', 'amount', 'due_date', 'status']
        widgets = {'due_date': forms.DateInput(attrs={'type': 'date'})}
