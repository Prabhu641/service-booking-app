from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Brand, Service, DeviceModel
from .serializers import (
    BrandSerializer,
    ServiceSerializer,
    DeviceModelSerializer,
    BookingSerializer
)

@api_view(["GET"])
def get_brands(request):
    brands = Brand.objects.all().order_by("name")
    serializer = BrandSerializer(brands, many=True)
    return Response(serializer.data)

@api_view(["GET"])
def get_models(request):
    brand_id = request.GET.get("brand_id")

    if not brand_id:
        return Response(
            {"error": "brand_id is required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    models = DeviceModel.objects.filter(brand_id=brand_id).order_by("name")
    serializer = DeviceModelSerializer(models, many=True)
    return Response(serializer.data)

@api_view(["GET"])
def get_services(request):
    model_id = request.GET.get("model_id")

    if not model_id:
        return Response(
            {"error": "model_id is required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    services = Service.objects.filter(device_model_id=model_id).order_by("price")
    serializer = ServiceSerializer(services, many=True)
    return Response(serializer.data)

@api_view(["POST"])
def create_booking(request):
    serializer = BookingSerializer(data=request.data)

    if serializer.is_valid():
        booking = serializer.save()
        return Response(
            {"message": "Booking created", "booking_id": booking.id},
            status=status.HTTP_201_CREATED
        )
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)