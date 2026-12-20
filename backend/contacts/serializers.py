from rest_framework import serializers

from .models import ContactMessage

DIVISION_KEYWORDS = {
    ContactMessage.Division.INDUSTRIAL: ("industrial", "manufactur", "process", "lean"),
    ContactMessage.Division.IT: ("it ", "it-", "software", "network", "automation", "it services"),
    ContactMessage.Division.LOGISTICS: ("logistic", "warehous", "cross-dock", "transport", "supply"),
}


def guess_division(subject: str) -> str:
    text = f"{subject.lower()} "
    for division, words in DIVISION_KEYWORDS.items():
        if any(word in text for word in words):
            return division
    return ContactMessage.Division.GENERAL


class ContactMessageSerializer(serializers.ModelSerializer):
    # Honeypot: hidden from people, bots fill it in.
    website = serializers.CharField(required=False, allow_blank=True, write_only=True)

    class Meta:
        model = ContactMessage
        fields = ["id", "name", "email", "subject", "message", "website", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_name(self, value: str) -> str:
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError("Please enter your full name.")
        return value

    def validate_message(self, value: str) -> str:
        value = value.strip()
        if len(value) < 10:
            raise serializers.ValidationError("Please tell us a little more (at least 10 characters).")
        return value

    def create(self, validated_data):
        validated_data.pop("website", None)
        validated_data["division"] = guess_division(validated_data.get("subject", ""))
        return super().create(validated_data)
