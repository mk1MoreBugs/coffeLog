from django.urls import path, include
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'pourings', 'coffeLog.api.PouringViewSet', basename='pouring')
router.register(r'packs', 'coffeLog.api.CoffeePackViewSet', basename='pack')
router.register(r'water', 'coffeLog.api.WaterBatchViewSet', basename='water')
router.register(r'grinders', 'coffeLog.api.GrinderViewSet', basename='grinder')
router.register(r'sessions', 'coffeLog.api.SessionViewSet', basename='session')

urlpatterns = [
    path('api/', include(router.urls)),
]
