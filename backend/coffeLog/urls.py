# Исправлено для запуска: router.register получал строковые пути вместо классов.
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from coffeLog.api import (
    BrewLogViewSet,
    CoffeePackViewSet,
    GrinderViewSet,
    PouringViewSet,
    WaterSourceViewSet,
)

router = DefaultRouter()
router.register(r'pourings', PouringViewSet, basename='pouring')
router.register(r'packs', CoffeePackViewSet, basename='pack')
router.register(r'water', WaterSourceViewSet, basename='water')
router.register(r'grinders', GrinderViewSet, basename='grinder')
router.register(r'brew-logs', BrewLogViewSet, basename='brew-log')

urlpatterns = [
    path('', include(router.urls)),
]
