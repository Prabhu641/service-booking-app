from django.contrib import admin
from .models import Brand, DeviceModel, Service, Booking

admin.site.register(Brand)
admin.site.register(DeviceModel)
admin.site.register(Service)
admin.site.register(Booking)