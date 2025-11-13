from django.urls import path
from .views_generic import LoanListCreateGenericAPIView, LoanRetrieveUpdateDestroyGenericAPIView

urlpatterns = [
    path('loans/', LoanListCreateGenericAPIView.as_view(), name='loan-list-create'),
    path('loans/<int:pk>/', LoanRetrieveUpdateDestroyGenericAPIView.as_view(), name='loan-detail'),
]