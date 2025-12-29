
from django.conf import settings
from django.contrib import admin
from django.urls import path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView
)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

]

if settings.SHOW_API_DOCS:
    urlpatterns += [
        path(
            'api/docs/swagger/',
            SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'
        ),
        path(
            'api/docs/redoc/',
            SpectacularRedocView.as_view(url_name='schema'), name='redoc'
        )
    ]
