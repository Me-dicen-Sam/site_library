from django.shortcuts import render
from django.http import HttpResponse  # ← AGREGAR
from rest_framework import viewsets
from .models import Loan
from .serializers import LoanSerializer

def home(request):     
    return HttpResponse("Bienvenidos! - Aplicación Préstamos")  # ← AHORA FUNCIONA

class LoanViewSet(viewsets.ModelViewSet):
    queryset = Loan.objects.all()
    serializer_class = LoanSerializer