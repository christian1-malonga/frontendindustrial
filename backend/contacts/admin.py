from django.contrib import admin

from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ["created_at", "name", "email", "subject", "division", "status"]
    list_filter = ["status", "division", "created_at"]
    search_fields = ["name", "email", "subject", "message"]
    list_editable = ["status"]
    readonly_fields = ["name", "email", "subject", "message", "ip_address", "created_at"]
    fields = ["status", "division", "internal_notes", "name", "email", "subject", "message", "ip_address", "created_at"]
    actions = ["mark_answered", "mark_spam"]

    @admin.action(description="Mark selected as answered")
    def mark_answered(self, request, queryset):
        queryset.update(status=ContactMessage.Status.ANSWERED)

    @admin.action(description="Mark selected as spam")
    def mark_spam(self, request, queryset):
        queryset.update(status=ContactMessage.Status.SPAM)
