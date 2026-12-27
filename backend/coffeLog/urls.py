from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('common.api.urls')),
    path('api/', include('beans.api.urls')),
    path('api/', include('brews.api.urls')),
    path('api/', include('grinders.api.urls')),
    path('api/', include('water.api.urls')),
]
