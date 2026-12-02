from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from eventos.api import eventosViewSet, inscripcionesViewSet
router = DefaultRouter()
router.register("eventos", eventosViewSet)
router.register("inscripciones", inscripcionesViewSet)
urlpatterns = [
path("admin/", admin.site.urls),
path("api/", include(router.urls)),
]