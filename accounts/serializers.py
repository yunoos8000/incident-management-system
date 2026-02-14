from rest_framework import serializers
from .models import User
from .utils import get_location_from_pin


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            "full_name",
            "username",
            "email",
            "password",
            "phone",
            "address",
            "pin_code",
        ]

    def create(self, validated_data):
        # pin = validated_data.get("pin_code")
        # city, country = get_location_from_pin(pin)

        # print("ENTER CITY", city, country)

        user = User.objects.create_user(
            username=validated_data["username"],
            full_name=validated_data["full_name"],
            email=validated_data["email"],
            password=validated_data["password"],
            phone=validated_data["phone"],
            address=validated_data["address"],
            # pin_code=validated_data["pin_code"],
            pin_code="324002",
            city="Kota",
            country="India",
            # pin_code=pin,
            # city=city,
            # country=country,
        )
        return user
