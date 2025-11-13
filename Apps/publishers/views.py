from django.shortcuts import render
from django.http import HttpResponse  # ← AGREGAR
from rest_framework import viewsets
from .models import Publisher
from .serializers import PublisherSerializer

def home(request):     
    return HttpResponse("Bienvenidos! - Aplicación Editoriales")  # ← AHORA FUNCIONA

class PublisherViewSet(viewsets.ModelViewSet):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer