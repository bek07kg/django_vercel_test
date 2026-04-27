from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        USER = 'USER', 'Автор / Простой пользователь'
        ORGANIZATION = 'ORG', 'Организация'
        MODERATOR = 'MOD', 'Модератор'
        ADMIN = 'ADMIN', 'Администратор'

    role = models.CharField(
        max_length=10, 
        choices=Role.choices, 
        default=Role.USER,
        verbose_name="Роль пользователя"
    )

    bio = models.TextField("О себе / Описание организации", max_length=500, blank=True)
    avatar = models.ImageField("Аватар", upload_to='avatars/', null=True, blank=True)
    is_verified = models.BooleanField("Верифицирован", default=False)
    
    website = models.URLField("Сайт / Соцсети", blank=True)

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

