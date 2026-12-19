from django.urls import path, include
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'pourings', 'coffeLog.api.pourings.PouringViewSet', basename='pouring')
router.register(r'packs', 'coffeLog.api.coffee_packs.CoffeePackViewSet', basename='pack')
router.register(r'water', 'coffeLog.api.water_batches.WaterBatchViewSet', basename='water')
router.register(r'grinders', 'coffeLog.api.grinders.GrinderViewSet', basename='grinder')
router.register(r'sessions', 'coffeLog.api.sessions.SessionViewSet', basename='session')
router.register(r'session-pourings', 'coffeLog.api.session_pourings.SessionPouringViewSet', basename='session-pouring')

urlpatterns = [
    path('api/', include(router.urls)),
]
