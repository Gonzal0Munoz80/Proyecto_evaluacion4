from rest_framework import serializers
from .models import eventos, inscripciones

class InscripcionesSerializer(serializers.ModelSerializer):
    evento_nombre = serializers.ReadOnlyField(source='evento.nombre')
    usuario = serializers.ReadOnlyField(source='usuario.username')

    class Meta:
        model = inscripciones
        fields = ['id', 'evento', 'evento_nombre', 'usuario', 'cantidad', 'creada']
        read_only_fields = ['id', 'usuario', 'creada']

    def validate_cantidad(self, valor):
        if valor < 1 or valor > 5:
            raise serializers.ValidationError("La cantidad de inscripciones debe estar entre 1 y 5.")
        return valor

    def validate(self, datos):
        evento = datos.get('evento')
        cantidad = datos.get('cantidad', 1)
        if evento is not None and cantidad > evento.cupos_disponibles():
            raise serializers.ValidationError("No hay suficientes cupos disponibles para este evento.")
        return datos

class eventosSerializer(serializers.ModelSerializer):
    cupos_disponibles = serializers.ReadOnlyField()

    class Meta:
        model = eventos
        fields = ['id', 'nombre', 'lugar', 'descripcion', 'valor', 'cupos', 'activo', 'cupos_disponibles']


    def validate_cupos(self, valor):
        if valor < 1:
            raise serializers.ValidationError("El número de cupos no puede ser negativo.")
        return valor