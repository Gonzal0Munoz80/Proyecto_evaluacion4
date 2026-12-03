from rest_framework import mixins, viewsets
from rest_framework import permissions
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import eventos, inscripciones
from .serializers import eventosSerializer, InscripcionesSerializer


class eventosViewSet(mixins.ListModelMixin,
                     mixins.CreateModelMixin,
                     viewsets.GenericViewSet):
    queryset = eventos.objects.filter(activo=True)
    serializer_class = eventosSerializer
    permission_classes = [permissions.isAuthenticatedOrReadOnly]


class inscripcionesViewSet(mixins.ListModelMixin,
                           mixins.CreateModelMixin,
                           viewsets.GenericViewSet):
    queryset = inscripciones.objects.all()
    serializer_class = InscripcionesSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return inscripciones.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

