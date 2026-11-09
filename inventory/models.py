from django.db import models
from django.conf import settings
from projects.models import Project

class Material(models.Model):
    name = models.CharField(max_length=100)
    unit = models.CharField(max_length=20, default='pcs')
    current_stock = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} ({self.current_stock} {self.unit})"

class StockTransaction(models.Model):
    TYPES = [('IN', 'Received'), ('OUT', 'Issued')]
    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name='transactions')
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.PositiveIntegerField()
    transaction_type = models.CharField(max_length=3, choices=TYPES)
    date = models.DateTimeField(auto_now_add=True)
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Update material stock
        if self.transaction_type == 'IN':
            self.material.current_stock += self.quantity
        elif self.transaction_type == 'OUT':
            self.material.current_stock -= self.quantity
        self.material.save()
