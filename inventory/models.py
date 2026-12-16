from django.db import models
from django.db import transaction
from django.db.models import F
from django.core.exceptions import ValidationError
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

    def clean(self):
        super().clean()
        if not self.material_id or self.quantity is None or self.transaction_type not in dict(self.TYPES):
            return
        if self.quantity <= 0:
            raise ValidationError('Transaction quantity must be greater than zero.')
        old = type(self).objects.get(pk=self.pk) if self.pk else None
        changes = {}
        if old:
            changes[old.material_id] = -old.quantity if old.transaction_type == 'IN' else old.quantity
        change = self.quantity if self.transaction_type == 'IN' else -self.quantity
        changes[self.material_id] = changes.get(self.material_id, 0) + change
        for material_id, delta in changes.items():
            if delta < 0 and not Material.objects.filter(
                pk=material_id, current_stock__gte=-delta
            ).exists():
                raise ValidationError('Insufficient stock for this transaction.')

    @transaction.atomic
    def save(self, *args, **kwargs):
        if self.quantity <= 0:
            raise ValidationError('Transaction quantity must be greater than zero.')

        old = type(self).objects.get(pk=self.pk) if self.pk else None
        changes = {}
        if old:
            changes[old.material_id] = -old.quantity if old.transaction_type == 'IN' else old.quantity
        change = self.quantity if self.transaction_type == 'IN' else -self.quantity
        changes[self.material_id] = changes.get(self.material_id, 0) + change

        super().save(*args, **kwargs)
        for material_id, delta in sorted(changes.items()):
            if delta < 0:
                updated = Material.objects.filter(
                    pk=material_id, current_stock__gte=-delta
                ).update(current_stock=F('current_stock') + delta)
                if not updated:
                    raise ValidationError('Insufficient stock for this transaction.')
            elif delta > 0:
                Material.objects.filter(pk=material_id).update(
                    current_stock=F('current_stock') + delta
                )

    @transaction.atomic
    def delete(self, *args, **kwargs):
        delta = -self.quantity if self.transaction_type == 'IN' else self.quantity
        if delta < 0:
            updated = Material.objects.filter(
                pk=self.material_id, current_stock__gte=-delta
            ).update(current_stock=F('current_stock') + delta)
            if not updated:
                raise ValidationError('Cannot remove a receipt while its stock is in use.')
        else:
            Material.objects.filter(pk=self.material_id).update(
                current_stock=F('current_stock') + delta
            )
        return super().delete(*args, **kwargs)
