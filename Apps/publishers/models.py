from django.db import models

class Publisher(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Activo'),
        ('INACTIVE', 'Inactivo'),
    ]

    name = models.CharField(max_length=100, help_text="Nombre de la editorial")
    address = models.CharField(max_length=200, help_text="Dirección de la editorial")
    phone = models.CharField(max_length=15, help_text="Teléfono de la editorial")
    email = models.EmailField(help_text="Email de la editorial")
    status = models.CharField(
        max_length=8,
        choices=STATUS_CHOICES,
        default='ACTIVE',
        help_text="Estado de la editorial"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "editorial"
        verbose_name_plural = "editoriales"