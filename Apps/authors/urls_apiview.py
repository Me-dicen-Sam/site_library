from django.urls import path
from .views_apiview import AuthorListCreateAPIView, AuthorRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('authors/', AuthorListCreateAPIView.as_view(), name='author-list-create'),
    path('authors/<int:pk>/', AuthorRetrieveUpdateDestroyAPIView.as_view(), name='author-detail'),
]