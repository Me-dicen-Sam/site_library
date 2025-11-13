from django.urls import path
from .views_generic import AuthorListCreateGenericAPIView, AuthorRetrieveUpdateDestroyGenericAPIView

urlpatterns = [
    path('authors/', AuthorListCreateGenericAPIView.as_view(), name='author-list-create'),
    path('authors/<int:pk>/', AuthorRetrieveUpdateDestroyGenericAPIView.as_view(), name='author-detail'),
]