from django.urls import path

from .views import (
    get_brands,
    get_models,
    get_services,
    create_booking
)

urlpatterns = [
    path("brands/", get_brands),
    path("models/", get_models),
    path("services/", get_services),
    path("bookings/", create_booking),
]