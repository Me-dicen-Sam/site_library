from django.urls import path
from .views_generic import PublisherListCreateGenericAPIView, PublisherRetrieveUpdateDestroyGenericAPIView

urlpatterns = [
    path('publishers/', PublisherListCreateGenericAPIView.as_view(), name='publisher-list-create'),
    path('publishers/<int:pk>/', PublisherRetrieveUpdateDestroyGenericAPIView.as_view(), name='publisher-detail'),
]