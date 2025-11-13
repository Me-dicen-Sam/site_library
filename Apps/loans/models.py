from django.db import models
from Apps.students.models import Student
from Apps.books.models import Book

class Loan(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Activo'),
        ('INACTIVE', 'Inactivo'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, help_text="Estudiante que solicita el préstamo")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, help_text="Libro prestado")
    loan_date = models.DateField(auto_now_add=True, help_text="Fecha de préstamo")
    return_date = models.DateField(help_text="Fecha de devolución")
    returned = models.BooleanField(default=False, help_text="¿Libro devuelto?")
    status = models.CharField(
        max_length=8,
        choices=STATUS_CHOICES,
        default='ACTIVE',
        help_text="Estado del préstamo"
    )

    def __str__(self):
        return f"Préstamo: {self.book.title} - {self.student.name}"

    class Meta:
        verbose_name = "préstamo"
        verbose_name_plural = "préstamos"