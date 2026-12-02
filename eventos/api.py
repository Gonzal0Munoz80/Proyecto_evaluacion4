from rest_framework import mixins, viewsets
from .models import eventos
from .serializers import eventosSerializer


class eventosViewSet(mixins.ListModelMixin,
                     mixins.CreateModelMixin,
                     viewsets.GenericViewSet):
    queryset = eventos.objects.filter(activo=True)
    serializer_class = eventosSerializer