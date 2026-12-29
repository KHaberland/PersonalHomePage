"""
URL configuration for config project.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

from apps.users.admin_forms import EmailOrUsernameAdminAuthenticationForm

# Надёжнее, чем только AppConfig.ready(): форма входа в /manage/
admin.site.login_form = EmailOrUsernameAdminAuthenticationForm

urlpatterns = [
    path("manage/", admin.site.urls),
    path("ckeditor5/", include("django_ckeditor_5.urls")),
    path("api/", include("apps.users.urls")),
    path("api/", include("apps.blog.urls")),
    path("api/", include("apps.pages.urls")),
    path("api/", include("apps.calculators.urls")),
    path("api/", include("apps.media.urls")),
    path("api/", include("apps.leads.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
else:
    # static() работает только при DEBUG=True. На проде файлы из MEDIA_ROOT
    # отдаёт само приложение, пока нет отдельного веб-сервера или S3.
    media_prefix = settings.MEDIA_URL.lstrip("/")
    urlpatterns += [
        re_path(
            rf"^{media_prefix}(?P<path>.*)$",
            serve,
            {"document_root": settings.MEDIA_ROOT},
        ),
    ]
