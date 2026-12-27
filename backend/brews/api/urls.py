from django.urls import path

from brews.api.views import (
    BrewLogDetailView,
    BrewLogListCreateView,
    PouringDetailView,
    PouringListCreateView,
)

app_name = 'brews'

urlpatterns = [
    path('pourings/', PouringListCreateView.as_view(), name='pouring-list'),
    path(
        'pourings/<uuid:pk>/',
        PouringDetailView.as_view(),
        name='pouring-detail',
    ),
    path('brew-logs/', BrewLogListCreateView.as_view(), name='brew-log-list'),
    path(
        'brew-logs/<uuid:pk>/',
        BrewLogDetailView.as_view(),
        name='brew-log-detail',
    ),
]
