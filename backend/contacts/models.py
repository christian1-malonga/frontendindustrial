from django.db import models


class ContactMessage(models.Model):
    """An enquiry sent from the website's contact form."""

    class Division(models.TextChoices):
        INDUSTRIAL = "industrial", "Industrial engineering"
        IT = "it", "IT & automation"
        LOGISTICS = "logistics", "Logistics"
        GENERAL = "general", "General"

    class Status(models.TextChoices):
        NEW = "new", "New"
        IN_PROGRESS = "in_progress", "In progress"
        ANSWERED = "answered", "Answered"
        SPAM = "spam", "Spam"

    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField(max_length=5000)
    division = models.CharField(max_length=20, choices=Division.choices, default=Division.GENERAL)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)
    internal_notes = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.name} — {self.subject or 'No subject'}"
