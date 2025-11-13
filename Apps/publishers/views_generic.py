from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Publisher
from .serializers import PublisherSerializer

class PublisherListCreateGenericAPIView(ListCreateAPIView):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer

class PublisherRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer