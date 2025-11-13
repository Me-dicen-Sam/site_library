from django.db import models

class Author(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Activo'),
        ('INACTIVE', 'Inactivo'),
    ]

    name = models.CharField(max_length=100, help_text="Ingrese el nombre del autor")
    birth_date = models.DateField(null=True, blank=True, help_text="Fecha de nacimiento")
    nationality = models.CharField(max_length=50, help_text="Nacionalidad del autor")
    biography = models.TextField(blank=True, help_text="Biografía del autor")
    status = models.CharField(
        max_length=8,
        choices=STATUS_CHOICES,
        default='ACTIVE',
        help_text="Estado del autor"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "autor"
        verbose_name_plural = "autores"