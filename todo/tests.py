from django.test import TestCase
from django.urls import reverse

from todo.models import Tag, Task


class TodoAppTests(TestCase):
    def setUp(self):
        self.tag_home = Tag.objects.create(name="Home")
        self.tag_work = Tag.objects.create(name="Work")
        self.task_old = Task.objects.create(content="Old task")
        self.task_new = Task.objects.create(content="New task")
        self.task_new.tags.add(self.tag_home)

    def test_tag_str(self):
        self.assertEqual(str(self.tag_home), "Home")

    def test_task_list_ordering_and_status(self):
        self.task_new.is_done = True
        self.task_new.save(update_fields=["is_done"])

        response = self.client.get(reverse("todo:task-list"))
        self.assertEqual(response.status_code, 200)
        tasks = list(response.context["tasks"])
        self.assertEqual(tasks, [self.task_old, self.task_new])

    def test_toggle_requires_post(self):
        url = reverse("todo:task-toggle", args=[self.task_old.pk])

        get_resp = self.client.get(url)
        self.assertEqual(get_resp.status_code, 405)
        self.task_old.refresh_from_db()
        self.assertFalse(self.task_old.is_done)

        post_resp = self.client.post(url)
        self.assertRedirects(post_resp, reverse("todo:task-list"))
        self.task_old.refresh_from_db()
        self.assertTrue(self.task_old.is_done)

    def test_task_crud(self):
        create_url = reverse("todo:task-create")
        resp = self.client.post(
            create_url,
            {"content": "Created task", "tags": [self.tag_work.pk]},
        )
        self.assertRedirects(resp, reverse("todo:task-list"))
        created = Task.objects.get(content="Created task")

        update_url = reverse("todo:task-update", args=[created.pk])
        resp = self.client.post(
            update_url,
            {"content": "Updated task", "tags": [self.tag_home.pk]},
        )
        self.assertRedirects(resp, reverse("todo:task-list"))
        created.refresh_from_db()
        self.assertEqual(created.content, "Updated task")

        delete_url = reverse("todo:task-delete", args=[created.pk])
        resp = self.client.post(delete_url)
        self.assertRedirects(resp, reverse("todo:task-list"))
        self.assertFalse(Task.objects.filter(pk=created.pk).exists())

    def test_tag_list_and_crud(self):
        resp = self.client.get(reverse("todo:tag-list"))
        self.assertEqual(resp.status_code, 200)

        resp = self.client.post(reverse("todo:tag-create"), {"name": "Urgent"})
        self.assertRedirects(resp, reverse("todo:tag-list"))
        tag = Tag.objects.get(name="Urgent")

        resp = self.client.post(
            reverse("todo:tag-update", args=[tag.pk]),
            {"name": "Critical"},
        )
        self.assertRedirects(resp, reverse("todo:tag-list"))
        tag.refresh_from_db()
        self.assertEqual(tag.name, "Critical")

        resp = self.client.post(reverse("todo:tag-delete", args=[tag.pk]))
        self.assertRedirects(resp, reverse("todo:tag-list"))
        self.assertFalse(Tag.objects.filter(pk=tag.pk).exists())
