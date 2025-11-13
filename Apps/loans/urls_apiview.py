from django.urls import path
from .views_apiview import LoanListCreateAPIView, LoanRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('loans/', LoanListCreateAPIView.as_view(), name='loan-list-create'),
    path('loans/<int:pk>/', LoanRetrieveUpdateDestroyAPIView.as_view(), name='loan-detail'),
]