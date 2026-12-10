from django.test import TestCase

# Create your tests here.

from django.urls import reverse
from .models import User, Doctor


class Chapter4ViewsTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(username='testadmin', password='test-password')
        self.doctor = Doctor.objects.create(username='doctor', license_number='123456')

    def test_public_response_and_private_pages(self):
        self.assertContains(self.client.get(reverse('hello')), 'Hello world')
        self.assertEqual(self.client.get(reverse('index')).status_code, 302)
        self.client.force_login(self.admin)
        for name in ['index', 'list_doctors', 'list_doctors_text', 'list_patients', 'list_specialties', 'list_appointments']:
            self.assertEqual(self.client.get(reverse(name)).status_code, 200)
        self.assertContains(self.client.get(reverse('list_doctors')), 'Doctor')
        for name in ['doctor_detail', 'doctor_detail_regex']:
            self.assertEqual(self.client.get(reverse(name, args=[self.doctor.pk])).status_code, 200)
            self.assertEqual(self.client.get(reverse(name, args=[999999])).status_code, 404)
        self.assertEqual(self.client.get(reverse('appointment_detail', args=[999999])).status_code, 404)
