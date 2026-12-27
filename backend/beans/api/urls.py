from django.urls import path

from beans.api.views import CoffeePackDetailView, CoffeePackListCreateView

app_name = 'beans'

urlpatterns = [
    path('packs/', CoffeePackListCreateView.as_view(), name='coffee-pack-list'),
    path(
        'packs/<uuid:pk>/',
        CoffeePackDetailView.as_view(),
        name='coffee-pack-detail',
    ),
]
