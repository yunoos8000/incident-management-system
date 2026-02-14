import random
from datetime import datetime
from django.db import models
from django.conf import settings
from django.db import transaction


class Incident(models.Model):

    TYPE_CHOICES = (
        ("Enterprise", "Enterprise"),
        ("Government", "Government"),
    )

    PRIORITY_CHOICES = (
        ("High", "High"),
        ("Medium", "Medium"),
        ("Low", "Low"),
    )

    STATUS_CHOICES = (
        ("Open", "Open"),
        ("In Progress", "In Progress"),
        ("Closed", "Closed"),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    incident_id = models.CharField(max_length=20, unique=True)
    incident_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    incident_details = models.TextField()
    reported_at = models.DateTimeField(auto_now_add=True)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Open")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def generate_unique_incident_id(self):
        year = datetime.now().year

        while True:
            random_number = random.randint(10000, 99999)
            new_id = f"RMG{random_number}{year}"

            if not Incident.objects.filter(incident_id=new_id).exists():
                return new_id

    def save(self, *args, **kwargs):
        if not self.incident_id:
            self.incident_id = self.generate_unique_incident_id()

        super().save(*args, **kwargs)

    def __str__(self):
        return self.incident_id
