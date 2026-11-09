from django.contrib import admin
from django.urls import path, include
from users.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout
    path('', dashboard, name='dashboard'),
    path('users/', include('users.urls')),
    path('projects/', include('projects.urls')),
    path('inventory/', include('inventory.urls')),
    path('procurement/', include('procurement.urls')),
    path('finance/', include('finance.urls')),
    path('reports/', include('reports.urls')),
]