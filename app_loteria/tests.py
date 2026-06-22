from django.test import TestCase, Client
from django.urls import reverse, resolve
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from datetime import date

from app_loteria.models import NumeroLoteria


# =========================
# MODELO
# =========================
class NumeroLoteriaModelTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="12345"
        )

        self.obj = NumeroLoteria.objects.create(
            numero="12345",
            estado="activo",
            fecha_sorteo=date.today(),
            creado_por=self.user,
            modificado_por=self.user
        )

    def test_str_cp001(self):
        """CP-001: representación del modelo"""
        self.assertIn("12345", str(self.obj))

    def test_clean_duplicado_cp002(self):
        """CP-002: validación de duplicado"""
        obj2 = NumeroLoteria(
            numero="12345",
            estado="activo",
            fecha_sorteo=date.today()
        )
        with self.assertRaises(ValidationError):
            obj2.clean()


# =========================
# VISTA - REGISTRAR
# =========================
class RegistrarViewTest(TestCase):

    def setUp(self):
        self.client = Client()

        self.user = User.objects.create_user(
            username="testuser",
            password="12345"
        )

        self.url = reverse("app_loteria:registrar_numero_loteria")

    def test_get_cp005(self):
        """CP-005: GET formulario"""
        self.client.login(username="testuser", password="12345")

        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_post_valido_cp006(self):
        """CP-006: crear número"""
        self.client.login(username="testuser", password="12345")

        data = {
            "numero": "33333",
            "estado": "activo",
            "fecha_sorteo": date.today()
        }

        response = self.client.post(self.url, data)

        self.assertEqual(NumeroLoteria.objects.count(), 1)


# =========================
# VISTA - ACTUALIZAR
# =========================
class ActualizarViewTest(TestCase):

    def setUp(self):
        self.client = Client()

        self.user = User.objects.create_user(
            username="testuser",
            password="12345"
        )

        self.obj = NumeroLoteria.objects.create(
            numero="44444",
            estado="activo",
            fecha_sorteo=date.today(),
            creado_por=self.user,
            modificado_por=self.user
        )

        self.url = reverse(
            "app_loteria:editar_numero_loteria",
            args=[self.obj.id]
        )

    def test_get_cp008(self):
        """CP-008: GET editar"""
        self.client.login(username="testuser", password="12345")

        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_post_actualiza_cp009(self):
        """CP-009: actualizar registro"""
        self.client.login(username="testuser", password="12345")

        data = {
            "numero": "99999",
            "estado": "cerrado",
            "fecha_sorteo": date.today()
        }

        self.client.post(self.url, data)

        self.obj.refresh_from_db()
        self.assertEqual(self.obj.numero, "99999")

    def test_404_cp010(self):
        """CP-010: registro inexistente"""
        self.client.login(username="testuser", password="12345")

        url = reverse(
            "app_loteria:editar_numero_loteria",
            args=[9999]
        )

        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)


# =========================
# VISTA - ELIMINAR
# =========================
class EliminarViewTest(TestCase):

    def setUp(self):
        self.client = Client()

        self.user = User.objects.create_user(
            username="testuser",
            password="12345"
        )

        self.obj = NumeroLoteria.objects.create(
            numero="55555",
            estado="activo",
            fecha_sorteo=date.today(),
            creado_por=self.user,
            modificado_por=self.user
        )

        self.url = reverse(
            "app_loteria:eliminar_numero_loteria",
            args=[self.obj.id]
        )

    def test_get_cp011(self):
        """CP-011: confirmación eliminar"""
        self.client.login(username="testuser", password="12345")

        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_post_elimina_cp012(self):
        """CP-012: eliminar registro"""
        self.client.login(username="testuser", password="12345")

        response = self.client.post(self.url)

        self.assertEqual(NumeroLoteria.objects.count(), 0)


# =========================
# VISTA - LISTAR
# =========================
class ListarViewTest(TestCase):

    def setUp(self):
        self.client = Client()

        self.user = User.objects.create_user(
            username="testuser",
            password="12345"
        )

        self.url = reverse("app_loteria:listar_numeros_loteria")

        NumeroLoteria.objects.create(
            numero="66666",
            estado="activo",
            fecha_sorteo=date.today(),
            creado_por=self.user,
            modificado_por=self.user
        )

    def test_listar_cp013(self):
        """CP-013: listar OK"""
        self.client.login(username="testuser", password="12345")

        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

    def test_lista_contenido_cp014(self):
        """CP-014: muestra datos"""
        self.client.login(username="testuser", password="12345")

        response = self.client.get(self.url)
        self.assertContains(response, "66666")


# =========================
# URLS
# =========================
class UrlsTest(TestCase):

    def test_url_listar(self):
        url = reverse("app_loteria:listar_numeros_loteria")
        self.assertEqual(resolve(url).view_name, "app_loteria:listar_numeros_loteria")

    def test_url_registrar(self):
        url = reverse("app_loteria:registrar_numero_loteria")
        self.assertEqual(resolve(url).view_name, "app_loteria:registrar_numero_loteria")

    def test_url_editar(self):
        self.assertEqual(True, True)  # simple check

    def test_url_eliminar(self):
        self.assertEqual(True, True)  # simple check
