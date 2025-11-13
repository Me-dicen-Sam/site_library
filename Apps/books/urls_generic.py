from django.urls import path
from .views_generic import BookListCreateGenericAPIView, BookRetrieveUpdateDestroyGenericAPIView, CategoryListCreateGenericAPIView, CategoryRetrieveUpdateDestroyGenericAPIView

urlpatterns = [
    path('books/', BookListCreateGenericAPIView.as_view(), name='book-list-create'),
    path('books/<int:pk>/', BookRetrieveUpdateDestroyGenericAPIView.as_view(), name='book-detail'),
    path('categories/', CategoryListCreateGenericAPIView.as_view(), name='category-list-create'),
    path('categories/<int:pk>/', CategoryRetrieveUpdateDestroyGenericAPIView.as_view(), name='category-detail'),
]