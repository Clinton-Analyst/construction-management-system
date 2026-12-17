from django import forms
from .models import Inspection

class InspectionForm(forms.ModelForm):
    result = forms.ChoiceField(
        choices=[('', 'Select an outcome'), *Inspection.RESULT],
    )

    class Meta:
        model = Inspection
        fields = ['project', 'title', 'description', 'result']
