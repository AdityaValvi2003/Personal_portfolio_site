from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("portfolio.urls")),
]

# Serve uploaded media files so admin-uploaded images are accessible on Render.
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
