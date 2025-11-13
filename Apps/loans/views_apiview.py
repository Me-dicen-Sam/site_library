from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Loan
from .serializers import LoanSerializer

class LoanListCreateAPIView(APIView):
    def get(self, request):
        loans = Loan.objects.select_related('student', 'book')
        serializer = LoanSerializer(loans, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = LoanSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoanRetrieveUpdateDestroyAPIView(APIView):
    def get_object(self, pk):
        try:
            return Loan.objects.select_related('student', 'book').get(pk=pk)
        except Loan.DoesNotExist:
            return None

    def get(self, request, pk):
        loan = self.get_object(pk)
        if not loan:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = LoanSerializer(loan)
        return Response(serializer.data)

    def put(self, request, pk):
        loan = self.get_object(pk)
        if not loan:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = LoanSerializer(loan, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        loan = self.get_object(pk)
        if not loan:
            return Response(status=status.HTTP_404_NOT_FOUND)
        loan.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)