from django.shortcuts import render
from django.http import HttpResponse 
from rest_framework import viewsets
from .models import Author
from .serializers import AuthorSerializer

def home(request):     
    return HttpResponse("Bienvenidos! - Aplicación Autores")

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer