from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from .models import ContactMessage

VALID = {"name": "Amina Diallo", "email": "amina@example.com", "subject": "Acme Ltd - Logistics Solutions",
         "message": "We need help organising our warehouse in Lefkoşa."}


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class ContactApiTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()

    def test_saves_the_enquiry_classifies_it_and_emails_the_team(self):
        res = self.client.post("/api/contacts/", VALID, format="json")
        self.assertEqual(res.status_code, 201)
        contact = ContactMessage.objects.get()
        self.assertEqual(contact.division, ContactMessage.Division.LOGISTICS)
        self.assertEqual(contact.status, ContactMessage.Status.NEW)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("Amina Diallo", mail.outbox[0].subject)

    def test_invalid_input_returns_one_readable_detail(self):
        res = self.client.post("/api/contacts/", {**VALID, "email": "not-an-email"}, format="json")
        self.assertEqual(res.status_code, 400)
        self.assertTrue(res.json()["detail"].startswith("Email:"))
        res = self.client.post("/api/contacts/", {**VALID, "message": "hi"}, format="json")
        self.assertIn("at least 10 characters", res.json()["detail"])
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_honeypot_silently_drops_bots(self):
        res = self.client.post("/api/contacts/", {**VALID, "website": "http://spam.example"}, format="json")
        self.assertEqual(res.status_code, 201)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_rate_limit_per_visitor(self):
        for _ in range(5):
            self.client.post("/api/contacts/", VALID, format="json")
        self.assertEqual(self.client.post("/api/contacts/", VALID, format="json").status_code, 429)
