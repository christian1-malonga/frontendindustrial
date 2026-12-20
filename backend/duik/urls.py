from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "DuikEnterprises — enquiries"
admin.site.site_title = "DuikEnterprises admin"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("contacts.urls")),
]
