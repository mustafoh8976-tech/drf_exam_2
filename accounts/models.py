from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    ROLES = (
        ('user', 'Обычный пользователь'),
        ('organizer', 'Организатор'),
        ('admin', 'Администратор'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLES, default='user')

    def __str__(self):
        return f"{self.user.username} - {self.role}"


def get_role(user):
    if user.is_superuser:
        return 'admin'
    profile, _ = Profile.objects.get_or_create(user=user)
    return profile.role