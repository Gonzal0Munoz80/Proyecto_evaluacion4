from rest_framework import serializers
from .models import eventos, inscripciones

class InscripcionesSerializer(serializers.ModelSerializer):
    eventos = serializers.PrimaryKeyRelatedField(queryset=eventos.objects.filter(activo=True))
evento_nombre = serializers.ReadOnlyField(source='eventos.nombre')
correo = serializers.EmailField(write_only=True)

class Meta:
    model = inscripciones
    fields = ['id', 'eventos', 'evento_nombre', 'correo','cantidad','creado']


def validate_Cantidad(self, valor):
    if valor < 1 or valor > 5:    
        raise serializers.ValidationError("La cantidad de inscripciones debe estar entre 1 y 5.")
    return valor

def validate(self,datos):
    cantidad = datos.get('cantidad',1)
    if cantidad > datos['eventos'].cupos_disponibles:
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