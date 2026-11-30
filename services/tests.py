from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse

from accounts.forms import UserForm
from accounts.permissions import ROLE_ADMIN, ROLE_ATTENDANT, ROLE_MECHANIC
from customers.models import Customer, Vehicle
from .forms import PartForm
from .models import ServiceOrder, StatusHistory


class OrderAccessAndTranslationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        groups = {name: Group.objects.get_or_create(name=name)[0] for name in (ROLE_ADMIN, ROLE_ATTENDANT, ROLE_MECHANIC)}
        cls.admin = User.objects.create_user("administrador", password="teste", first_name="Ana")
        cls.attendant = User.objects.create_user("atendente", password="teste", first_name="Beatriz")
        cls.mechanic_1 = User.objects.create_user("mecanico1", password="teste")
        cls.mechanic_2 = User.objects.create_user("mecanico2", password="teste")
        cls.admin.groups.add(groups[ROLE_ADMIN])
        cls.attendant.groups.add(groups[ROLE_ATTENDANT])
        cls.mechanic_1.groups.add(groups[ROLE_MECHANIC])
        cls.mechanic_2.groups.add(groups[ROLE_MECHANIC])
        cls.customer = Customer.objects.create(name="Cliente teste", phone="(11) 99999-0000")
        cls.vehicle = Vehicle.objects.create(owner=cls.customer, plate="ABC1D23", brand="Marca", model="Modelo", year=2024)
        cls.order = ServiceOrder.objects.create(vehicle=cls.vehicle, attendant=cls.attendant, mechanic=cls.mechanic_1, complaint="Ruído")
        StatusHistory.objects.create(order=cls.order, previous_status=ServiceOrder.Status.OPEN, new_status=ServiceOrder.Status.WAITING_DIAGNOSIS, actor=cls.attendant)

    def test_timeline_and_attendant_are_translated_for_admin(self):
        self.client.force_login(self.admin)
        response = self.client.get(reverse("order_detail", args=[self.order.pk]))
        self.assertContains(response, "Aguardando diagnóstico")
        self.assertContains(response, "Ordem criada por")
        self.assertContains(response, "Beatriz")
        self.assertContains(response, "Aguardando diagnóstico · Beatriz")

    def test_unassigned_mechanic_cannot_list_or_open_order(self):
        self.client.force_login(self.mechanic_2)
        self.assertNotContains(self.client.get(reverse("order_list")), self.order.number)
        self.assertEqual(self.client.get(reverse("order_detail", args=[self.order.pk])).status_code, 404)
        self.assertEqual(self.client.get(reverse("vehicle_detail", args=[self.vehicle.pk])).status_code, 404)
        self.assertEqual(self.client.get(reverse("customer_detail", args=[self.customer.pk])).status_code, 404)

    def test_assigned_mechanic_can_open_order(self):
        self.client.force_login(self.mechanic_1)
        self.assertEqual(self.client.get(reverse("order_detail", args=[self.order.pk])).status_code, 200)

    def test_active_fields_are_not_exposed(self):
        self.assertNotIn("is_active", UserForm().fields)
        self.assertNotIn("is_active", PartForm().fields)
