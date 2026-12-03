from decimal import Decimal

from django.contrib.admin.sites import AdminSite
from django.contrib.auth import get_user_model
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
        self.usuario = get_user_model().objects.create_user(
            username="ana",
            password="prueba-segura",
        )

    def test_lista_eventos(self):
        response = self.client.get("/api/eventos/")
        self.assertEqual(response.status_code, 200)

    def test_crea_inscripcion(self):
        self.client.force_authenticate(user=self.usuario)
        datos = {
            "evento": self.evento.pk,
            "cantidad": 2,
        }
        response = self.client.post("/api/inscripciones/", datos)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["usuario"], self.usuario.username)

    def test_rechaza_sin_cupos(self):
        self.client.force_authenticate(user=self.usuario)
        datos = {
            "evento": self.evento.pk,
            "cantidad": 4,
        }
        response = self.client.post("/api/inscripciones/", datos)
        self.assertEqual(response.status_code, 400)

    def test_requiere_autenticacion_para_inscribir(self):
        response = self.client.post(
            "/api/inscripciones/",
            {"evento": self.evento.pk, "cantidad": 1},
        )
        self.assertEqual(response.status_code, 401)

    def test_no_permite_eliminar_eventos(self):
        response = self.client.delete("/api/eventos/")
        self.assertEqual(response.status_code, 405)
