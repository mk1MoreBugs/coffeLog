from django.urls import include, path
from rest_framework.routers import DefaultRouter

from beans.api.views import CoffeePackViewSet

router = DefaultRouter()
router.register(r'packs', CoffeePackViewSet, basename='pack')

urlpatterns = [
    path('', include(router.urls)),
]
