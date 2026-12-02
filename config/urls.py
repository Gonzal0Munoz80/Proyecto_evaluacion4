from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from eventos.api import eventosViewSet
router = DefaultRouter()
router.register("eventos", eventosViewSet)
urlpatterns = [
path("admin/", admin.site.urls),
path("api/", include(router.urls)),
]