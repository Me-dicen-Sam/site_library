from django.urls import path
from .views_generic import StudentListCreateGenericAPIView, StudentRetrieveUpdateDestroyGenericAPIView

urlpatterns = [
    path('students/', StudentListCreateGenericAPIView.as_view(), name='student-list-create'),
    path('students/<int:pk>/', StudentRetrieveUpdateDestroyGenericAPIView.as_view(), name='student-detail'),
]