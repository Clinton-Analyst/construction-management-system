from django.db import models
from django.conf import settings
from projects.models import Project

class Inspection(models.Model):
    RESULT = [('PASS', 'Pass'), ('FAIL', 'Fail'), ('WARN', 'Warning')]
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='inspections')
    title = models.CharField(max_length=200)
    description = models.TextField()
    result = models.CharField(max_length=4, choices=RESULT, default='PASS')
    inspector = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.result}"
