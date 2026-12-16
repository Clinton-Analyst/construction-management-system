from django.test import TestCase
from django.core.exceptions import ValidationError
from .models import Material, StockTransaction
from .forms import StockTransactionForm


class StockTransactionTests(TestCase):
    def setUp(self):
        self.material = Material.objects.create(name='Cement', current_stock=0)

    def test_save_edit_and_delete_keep_stock_in_sync(self):
        receipt = StockTransaction.objects.create(
            material=self.material, quantity=10, transaction_type='IN'
        )
        receipt.save()
        self.material.refresh_from_db()
        self.assertEqual(self.material.current_stock, 10)

        receipt.quantity = 12
        receipt.save()
        self.material.refresh_from_db()
        self.assertEqual(self.material.current_stock, 12)

        issue = StockTransaction.objects.create(
            material=self.material, quantity=5, transaction_type='OUT'
        )
        self.material.refresh_from_db()
        self.assertEqual(self.material.current_stock, 7)
        issue.delete()
        self.material.refresh_from_db()
        self.assertEqual(self.material.current_stock, 12)

    def test_insufficient_stock_does_not_save_transaction(self):
        form = StockTransactionForm(data={
            'material': self.material.pk, 'quantity': 1, 'transaction_type': 'OUT'
        })
        self.assertFalse(form.is_valid())
        with self.assertRaises(ValidationError):
            StockTransaction.objects.create(
                material=self.material, quantity=1, transaction_type='OUT'
            )
        self.material.refresh_from_db()
        self.assertEqual(self.material.current_stock, 0)
        self.assertEqual(StockTransaction.objects.count(), 0)
