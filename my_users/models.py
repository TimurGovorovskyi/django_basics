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