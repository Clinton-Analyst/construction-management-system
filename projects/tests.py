from django.test import TestCase
from django.urls import reverse
from datetime import date
from users.models import CustomUser
from .models import Project, Task



class TaskProgressTests(TestCase):
    def setUp(self):
        self.user = CustomUser.objects.create_user(username='manager', password='example', role='PM')
        self.project = Project.objects.create(name='Site', start_date=date(2026, 1, 1))
        self.task = Task.objects.create(project=self.project, title='Foundation')
        self.client.force_login(self.user)

    def test_invalid_progress_does_not_crash_or_change_task(self):
        for value in ('bad', '-1', '101'):
            response = self.client.post(reverse('task_progress', args=[self.task.pk]), {'progress': value})
            self.assertRedirects(response, reverse('task_list'))
            self.task.refresh_from_db()
            self.assertEqual(self.task.progress, 0)

    def test_valid_progress_updates_task(self):
        response = self.client.post(reverse('task_progress', args=[self.task.pk]), {'progress': '100'})
        self.assertRedirects(response, reverse('task_list'))
        self.task.refresh_from_db()
        self.assertEqual(self.task.progress, 100)
        self.assertEqual(self.task.status, 'DONE')
