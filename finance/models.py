from django.db import models
from django.conf import settings
from projects.models import Project

class Invoice(models.Model):
    STATUS = [('PEND', 'Pending'), ('PAID', 'Paid'), ('OVER', 'Overdue')]
    invoice_number = models.CharField(max_length=30, unique=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    vendor = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    due_date = models.DateField()
    status = models.CharField(max_length=4, choices=STATUS, default='PEND')
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.invoice_number} - {self.vendor}"

class Payment(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    paid_on = models.DateField(auto_now_add=True)
    reference = models.CharField(max_length=100, blank=True)
