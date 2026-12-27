from django.urls import path

from water.api.views import WaterSourceDetailView, WaterSourceListCreateView

app_name = 'water'

urlpatterns = [
    path('water/', WaterSourceListCreateView.as_view(), name='water-source-list'),
    path(
        'water/<uuid:pk>/',
        WaterSourceDetailView.as_view(),
        name='water-source-detail',
    ),
]
