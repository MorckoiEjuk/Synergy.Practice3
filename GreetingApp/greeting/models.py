from django.db import models

class UserName(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name="Имя пользователя",
        help_text="Введите имя (максимум 100 символов)"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Имя"
        verbose_name_plural = "Имена"
        ordering = ['-id']  # Новые записи сверху