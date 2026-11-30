from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskManagementTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.user = user_model.objects.create_user(username="task-owner")
        self.other_user = user_model.objects.create_user(username="other-owner")
        self.task = Task.objects.create(
            owner=self.user,
            title="Prepare report",
            priority=Task.Priority.HIGH,
        )

    def test_task_defaults_and_string_representation(self):
        self.assertEqual(self.task.status, Task.Status.PENDING)
        self.assertEqual(self.task.priority, Task.Priority.HIGH)
        self.assertEqual(str(self.task), "Prepare report")

    def test_task_list_requires_login(self):
        response = self.client.get(reverse("tasks:list"))
        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('tasks:list')}",
        )

    def test_task_list_only_shows_current_users_tasks(self):
        Task.objects.create(owner=self.other_user, title="Private task")
        self.client.force_login(self.user)

        response = self.client.get(reverse("tasks:list"))

        self.assertContains(response, "Prepare report")
        self.assertNotContains(response, "Private task")

    def test_create_update_and_delete_task(self):
        self.client.force_login(self.user)
        create_response = self.client.post(
            reverse("tasks:create"),
            {
                "title": "Plan launch",
                "description": "Write checklist",
                "priority": Task.Priority.CRITICAL,
                "status": Task.Status.IN_PROGRESS,
                "due_date": "2026-12-01",
            },
        )

        self.assertRedirects(create_response, reverse("tasks:list"))
        task = Task.objects.get(title="Plan launch")
        self.assertEqual(task.owner, self.user)
        self.assertEqual(task.due_date, date(2026, 12, 1))

        update_response = self.client.post(
            reverse("tasks:update", args=[task.pk]),
            {
                "title": "Plan launch",
                "description": "Checklist complete",
                "priority": Task.Priority.HIGH,
                "status": Task.Status.COMPLETED,
                "due_date": "",
            },
        )
        self.assertRedirects(update_response, reverse("tasks:list"))
        task.refresh_from_db()
        self.assertEqual(task.status, Task.Status.COMPLETED)

        delete_response = self.client.post(reverse("tasks:delete", args=[task.pk]))
        self.assertRedirects(delete_response, reverse("tasks:list"))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())

    def test_users_cannot_edit_or_delete_another_users_task(self):
        self.client.force_login(self.other_user)

        self.assertEqual(
            self.client.get(reverse("tasks:update", args=[self.task.pk])).status_code,
            404,
        )
        self.assertEqual(
            self.client.post(reverse("tasks:delete", args=[self.task.pk])).status_code,
            404,
        )
