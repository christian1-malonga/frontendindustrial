from django.urls import path

from .views import ContactCreateView, HealthView

urlpatterns = [
    path("contacts/", ContactCreateView.as_view(), name="contact-create"),
    path("health/", HealthView.as_view(), name="health"),
]
