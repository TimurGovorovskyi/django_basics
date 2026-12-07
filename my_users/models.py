from django.db import models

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