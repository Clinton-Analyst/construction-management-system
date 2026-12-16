from django.contrib import admin
from django.db import transaction
from .models import Material, StockTransaction

admin.site.register(Material)
@admin.register(StockTransaction)
class StockTransactionAdmin(admin.ModelAdmin):
    @transaction.atomic
    def delete_queryset(self, request, queryset):
        for item in queryset:
            item.delete()

