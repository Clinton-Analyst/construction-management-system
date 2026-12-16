from django.urls import path
from . import views

urlpatterns = [
    path('', views.material_list, name='material_list'),
    path('new/', views.material_create, name='material_create'),
    path('transaction/', views.record_transaction, name='record_transaction'),
]
