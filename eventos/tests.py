from decimal import Decimal

from django.contrib.admin.sites import AdminSite
from django.test import TestCase
from django.utils.formats import number_format
from rest_framework.test import APITestCase

from .admin import EventosAdmin
from .models import eventos


class EventosAdminTests(TestCase):
    def test_price_is_formatted_as_pesos_in_admin(self):
        event = eventos(valor=Decimal("1234"))
        admin_view = EventosAdmin(eventos, AdminSite())

        self.assertEqual(
            admin_view.valor_en_pesos(event),
            f"$ {number_format(Decimal('1234'), use_l10n=True, force_grouping=True)}",
        )


class ApiTests(APITestCase):
    def setUp(self):
        self.evento = eventos.objects.create(
            nombre="Feria",
            lugar="X",
            descripcion="Evento de prueba",
            valor=Decimal("1000"),
            cupos=3,
        )

    def test_lista_eventos(self):
        response = self.client.get("/api/eventos/")
        self.assertEqual(response.status_code, 200)

    def test_crea_inscripcion(self):
        datos = {
            "evento": self.evento.pk,
            "nombre": "Ana",
            "correo": "ana@correo.cl",
            "cantidad": 2,
        }
        response = self.client.post("/api/inscripciones/", datos)
        self.assertEqual(response.status_code, 201)
        self.assertNotIn("correo", response.data)

    def test_rechaza_sin_cupos(self):
        datos = {
            "evento": self.evento.pk,
            "nombre": "Ana",
            "correo": "ana@correo.cl",
            "cantidad": 4,
        }
        response = self.client.post("/api/inscripciones/", datos)
        self.assertEqual(response.status_code, 400)

    def test_no_permite_eliminar_eventos(self):
        response = self.client.delete("/api/eventos/")
        self.assertEqual(response.status_code, 405)
