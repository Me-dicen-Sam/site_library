from django.shortcuts import render
from django.http import HttpResponse  # ← AGREGAR
from rest_framework import viewsets
from .models import Book
from .serializers import BookSerializer

def home(request):     
    return HttpResponse("Bienvenidos! - Aplicación Libros")  # ← AHORA FUNCIONA

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer