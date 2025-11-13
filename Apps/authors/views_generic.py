from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Author
from .serializers import AuthorSerializer

class AuthorListCreateGenericAPIView(ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class AuthorRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer