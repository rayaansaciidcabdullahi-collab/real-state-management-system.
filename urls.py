from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from estate import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", views.sign_in, name="login"),
    path("logout/", views.sign_out, name="logout"),
    path("", include("estate.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
