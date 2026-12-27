from django.urls import include, path
from rest_framework.routers import DefaultRouter

from grinders.api.views import GrinderViewSet

router = DefaultRouter()
router.register(r'grinders', GrinderViewSet, basename='grinder')

urlpatterns = [
    path('', include(router.urls)),
]
