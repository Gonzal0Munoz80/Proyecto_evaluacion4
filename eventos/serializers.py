from rest_framework import serializers
from .models import eventos, inscripciones

class eventosSerializer(serializers.ModelSerializer):
    cupos_disponibles = serializers.ReadOnlyField()

    class Meta:
        model = eventos
        fields = ['id', 'nombre', 'lugar', 'descripcion', 'valor', 'cupos', 'activo', 'cupos_disponibles']


    def validate_cupos(self, valor):
        if valor < 1:
            raise serializers.ValidationError("El número de cupos no puede ser negativo.")
        return valor