from rest_framework import viewsets
from .models import Loan
from .serializers import LoanSerializer

class LoanViewSet(viewsets.ModelViewSet):
    queryset = Loan.objects.select_related('student', 'book')
    serializer_class = LoanSerializer