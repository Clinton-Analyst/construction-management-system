from django.db import models
from django.conf import settings

class Project(models.Model):
    STATUS = [('PLAN', 'Planning'), ('ACTIVE', 'Active'),
              ('HOLD', 'On Hold'), ('DONE', 'Completed')]
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=200, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    budget = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    manager = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                null=True, blank=True, related_name='managed_projects')
    status = models.CharField(max_length=6, choices=STATUS, default='PLAN')

    def __str__(self):
        return self.name

class Task(models.Model):
    PRIORITY = [('LOW', 'Low'), ('MED', 'Medium'), ('HIGH', 'High')]
    STATUS = [('TODO', 'To Do'), ('PROG', 'In Progress'), ('DONE', 'Done')]
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                    null=True, blank=True)
    priority = models.CharField(max_length=4, choices=PRIORITY, default='MED')
    status = models.CharField(max_length=4, choices=STATUS, default='TODO')
    due_date = models.DateField(null=True, blank=True)
    progress = models.PositiveIntegerField(default=0)  # 0-100

    def __str__(self):
        return f"{self.title} ({self.project.name})"
