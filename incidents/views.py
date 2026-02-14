from django.shortcuts import render

# Create your views here.

from rest_framework import serializers
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Incident
from .serializers import IncidentSerializer
from .permissions import IsOwner


class IncidentViewSet(ModelViewSet):

    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer
    permission_classes = [IsAuthenticated, IsOwner]

    def get_queryset(self):
        queryset = Incident.objects.filter(user=self.request.user)
        incident_id = self.request.query_params.get("incident_id")

        if incident_id:
            queryset = queryset.filter(incident_id=incident_id)

        return queryset

    # logged-in user is automatically attached
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    # Any Incident which has state = closed should not be editable
    def update(self, request, *args, **kwargs):
        instance = self.get_object()

        if instance.status == "Closed":
            return Response({"error": "Closed incidents cannot be edited"}, status=400)

        return super().update(request, *args, **kwargs)
