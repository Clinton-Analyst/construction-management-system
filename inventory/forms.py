from django import forms
from .models import Material, StockTransaction

class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ['name', 'unit', 'current_stock', 'reorder_level']

class StockTransactionForm(forms.ModelForm):
    class Meta:
        model = StockTransaction
        fields = ['material', 'project', 'quantity', 'transaction_type']
