from rest_framework import serializers
from .models import Incident


class IncidentSerializer(serializers.ModelSerializer):

    reporter_name = serializers.SerializerMethodField()

    class Meta:
        model = Incident
        fields = [
            "incident_id",
            "incident_type",
            "incident_details",
            "priority",
            "status",
            "reported_at",
            "reporter_name",
        ]
        read_only_fields = ["incident_id", "reported_at", "reporter_name"]

    def get_reporter_name(self, obj):
        return obj.user.username
