from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AuthorViewSet

router = DefaultRouter()
router.register(r'', AuthorViewSet, basename='authors')  # ✅ CORREGIDO

urlpatterns = [
    path('', include(router.urls)),
]