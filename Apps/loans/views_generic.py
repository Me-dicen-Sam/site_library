from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Loan
from .serializers import LoanSerializer

class LoanListCreateGenericAPIView(ListCreateAPIView):
    queryset = Loan.objects.select_related('student', 'book')
    serializer_class = LoanSerializer

class LoanRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Loan.objects.select_related('student', 'book')
    serializer_class = LoanSerializer