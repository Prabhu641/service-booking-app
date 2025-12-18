import re
from rest_framework import serializers
from .models import Brand, DeviceModel, Service, Booking

class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ["id", "name", "logo"]

class DeviceModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeviceModel
        fields = ["id", "name", "image", "brand"]

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ["id", "name", "price", "device_model"]

class BookingSerializer(serializers.ModelSerializer):
    services = serializers.PrimaryKeyRelatedField(
        queryset = Service.objects.all(),
        many=True
    )

    class Meta:
        model = Booking
        fields = [
            "id", 
            "customer_name",
            "phone",
            "address",
            "device_model",
            "services",
            "status",
            "created_at",
        ]
        read_only_fields = ["status", "created_at"]

        def validate_phone(self, value):
              if not re.match(r"^[6-9]\d{9}$", value):
                  raise serializers.ValidationError("Invalid Phone Number")
              return value
        
        def validate(self, data):
            device_model = data["device_model"]
            services = data["services"]

            for service in services:
                if service.device_model != device_model:
                    raise serializers.ValidationError(
                        "Selected services do not belong to chosen device model"
                    )
                
                return data
