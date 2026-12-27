from django.urls import include, path
from rest_framework.routers import DefaultRouter

from water.api.views import WaterSourceViewSet

router = DefaultRouter()
router.register(r'water', WaterSourceViewSet, basename='water')

urlpatterns = [
    path('', include(router.urls)),
]
