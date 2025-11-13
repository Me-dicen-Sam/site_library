from django.db import models
from Apps.authors.models import Author
from Apps.publishers.models import Publisher

# ← AGREGAR MODELO CATEGORY ARRIBA DE BOOK
class Category(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Activo'),
        ('INACTIVE', 'Inactivo'),
    ]
    
    name = models.CharField(max_length=100, help_text="Nombre de la categoría")
    description = models.TextField(blank=True, help_text="Descripción de la categoría")
    status = models.CharField(
        max_length=8,
        choices=STATUS_CHOICES,
        default='ACTIVE',
        help_text="Estado de la categoría"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "categoría"
        verbose_name_plural = "categorías"

class Book(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Activo'),
        ('INACTIVE', 'Inactivo'),
    ]

    title = models.CharField(max_length=200, help_text="Título del libro")
    isbn = models.CharField(max_length=13, unique=True, help_text="ISBN del libro")
    publication_date = models.DateField(help_text="Fecha de publicación")
    pages = models.IntegerField(help_text="Número de páginas")
    language = models.CharField(max_length=50, help_text="Idioma del libro")
    author = models.ForeignKey(Author, on_delete=models.CASCADE, help_text="Autor del libro")
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE, help_text="Editorial del libro")
    # ← AGREGAR ESTA LÍNEA NUEVA
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL, 
        null=True,
        blank=True,
        help_text="Categoría del libro"
    )
    available = models.BooleanField(default=True, help_text="Disponible para préstamo")
    status = models.CharField(
        max_length=8,
        choices=STATUS_CHOICES,
        default='ACTIVE',
        help_text="Estado del libro"
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "libro"
        verbose_name_plural = "libros"