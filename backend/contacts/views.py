import logging

from django.conf import settings
from django.core.mail import send_mail
from rest_framework import status
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from .models import ContactMessage
from .serializers import ContactMessageSerializer

log = logging.getLogger(__name__)


def first_error(errors) -> str:
    """DRF returns {field: [messages]}; the website shows one readable sentence."""
    field, messages = next(iter(errors.items()))
    message = messages[0] if isinstance(messages, list) else str(messages)
    return message if field == "non_field_errors" else f"{field.capitalize()}: {message}"


class ContactCreateView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "contact"

    def post(self, request):
        serializer = ContactMessageSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({"detail": first_error(serializer.errors), "errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        if serializer.validated_data.get("website"):
            # Bot filled the honeypot: pretend success, store nothing.
            return Response({"detail": "Thank you, we'll be in touch."}, status=status.HTTP_201_CREATED)
        contact = serializer.save(ip_address=request.META.get("REMOTE_ADDR"))
        self.notify_team(contact)
        return Response({"detail": "Thank you, we'll be in touch within 24 hours.", "id": contact.id}, status=status.HTTP_201_CREATED)

    @staticmethod
    def notify_team(contact: ContactMessage) -> None:
        try:
            send_mail(
                subject=f"[Website] {contact.subject or 'New enquiry'} — {contact.name}",
                message=f"From: {contact.name} <{contact.email}>\nDivision: {contact.get_division_display()}\n\n{contact.message}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=settings.CONTACT_NOTIFY_EMAILS,
            )
        except Exception:  # the enquiry is saved even if e-mail delivery fails
            log.exception("Could not e-mail enquiry %s", contact.pk)


class HealthView(APIView):
    def get(self, request):
        return Response({"status": "ok"})
