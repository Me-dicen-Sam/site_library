from django.db import models

class Student(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Activo'),
        ('INACTIVE', 'Inactivo'),
    ]

    student_id = models.CharField(max_length=10, unique=True, help_text="ID del estudiante")
    name = models.CharField(max_length=100, help_text="Nombre del estudiante")
    last_name = models.CharField(max_length=100, help_text="Apellido del estudiante")
    email = models.EmailField(unique=True, help_text="Email del estudiante")
    phone = models.CharField(max_length=15, help_text="Teléfono del estudiante")
    career = models.CharField(max_length=100, help_text="Carrera del estudiante")
    status = models.CharField(
        max_length=8,
        choices=STATUS_CHOICES,
        default='ACTIVE',
        help_text="Estado del estudiante"
    )

    def __str__(self):
        return f"{self.name} {self.last_name}"

    class Meta:
        verbose_name = "estudiante"
        verbose_name_plural = "estudiantes"