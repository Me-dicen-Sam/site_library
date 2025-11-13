from rest_framework import serializers
from .models import Loan

class LoanSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.name', read_only=True)
    book_title = serializers.CharField(source='book.title', read_only=True)
    
    class Meta:
        model = Loan
        fields = '__all__'