from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PublisherViewSet

router = DefaultRouter()
router.register(r'', PublisherViewSet, basename='publishers')  # ✅ CAMBIO AQUÍ

urlpatterns = [
    path('', include(router.urls)),
]