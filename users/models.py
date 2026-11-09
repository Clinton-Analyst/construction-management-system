from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    class Roles(models.TextChoices):
        ADMIN = 'ADMIN', 'Administrator'
        PROJECT_MANAGER = 'PM', 'Project Manager'
        SITE_MANAGER = 'SM', 'Site Manager'
        CLERK = 'CW', 'Clerk of Works'
        STOREKEEPER = 'SK', 'Storekeeper'
        ACCOUNTANT = 'ACC', 'Accountant'
        PROCUREMENT = 'PROC', 'Procurement Officer'
        INTERN = 'INT', 'Intern'

    role = models.CharField(max_length=5, choices=Roles.choices, default=Roles.INTERN)
    phone_number = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

