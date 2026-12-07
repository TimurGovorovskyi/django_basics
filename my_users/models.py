from django.db import models
from django.utils import timezone

class CustomUser(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    ROLE_CHOICES = (
                ("admin", "Administrator"),
                ("mod", "Moderator"),
                ("user", "User")
                )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    age = models.IntegerField(null=True)
    surname = models.CharField(max_length=100, null=True)


# Модель Task (title, description, status, assigned_user)
class Task(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    stauts = models.BooleanField()
    assigned_user = models.ForeignKey(CustomUser,
                                      on_delete=models.SET_NULL,
                                      null=True,
                                      blank=True,
                                      related_name="tasks")

class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва")
    content = models.TextField(verbose_name="Зміст")
    published_date = models.DateTimeField(default=timezone.now, verbose_name="Дата публікації")

    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="Пост"
    )
    author = models.CharField(max_length=100, verbose_name="Автор")
    text = models.TextField(verbose_name="Текст коментаря")
    created_date = models.DateTimeField(default=timezone.now, verbose_name="Дата створення")

    def __str__(self):
        return f"Коментар від {self.author} до '{self.post.title}'"