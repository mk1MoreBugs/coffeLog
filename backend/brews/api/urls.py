from django.urls import include, path
from rest_framework.routers import DefaultRouter

from brews.api.views import BrewLogViewSet, PouringViewSet

router = DefaultRouter()
router.register(r'pourings', PouringViewSet, basename='pouring')
router.register(r'brew-logs', BrewLogViewSet, basename='brew-log')

urlpatterns = [
    path('', include(router.urls)),
]
