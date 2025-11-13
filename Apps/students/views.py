from django.shortcuts import render
from django.http import HttpResponse  # ← AGREGAR
from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer

def home(request):     
    return HttpResponse("Bienvenidos! - Aplicación Estudiantes")  # ← AHORA FUNCIONA

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer