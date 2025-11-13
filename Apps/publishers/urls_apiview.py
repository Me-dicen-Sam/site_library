from django.urls import path
from .views_apiview import PublisherListCreateAPIView, PublisherRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('publishers/', PublisherListCreateAPIView.as_view(), name='publisher-list-create'),
    path('publishers/<int:pk>/', PublisherRetrieveUpdateDestroyAPIView.as_view(), name='publisher-detail'),
]