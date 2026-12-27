from django.urls import path

from grinders.api.views import GrinderDetailView, GrinderListCreateView

app_name = 'grinders'

urlpatterns = [
    path('grinders/', GrinderListCreateView.as_view(), name='grinder-list'),
    path(
        'grinders/<uuid:pk>/',
        GrinderDetailView.as_view(),
        name='grinder-detail',
    ),
]
