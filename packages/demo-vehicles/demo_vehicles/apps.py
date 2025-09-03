from django.apps import AppConfig
from django.db import models


class DemoVehiclesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'demo_vehicles'
    verbose_name = 'Demo Vehicles'

    def ready(self):
        """Called when Django is fully loaded"""
        self._add_conditional_fields()

    def _add_conditional_fields(self):
        """Add conditional fields based on available packages"""
        from .models import Vehicle

        # Check if demo_persons is available and add registered_keeper field
        try:
            from demo_persons.models import Person
            if not hasattr(Vehicle, 'registered_keeper'):
                Vehicle.add_to_class('registered_keeper',
                    models.ForeignKey(Person, on_delete=models.CASCADE, null=True, blank=True))
        except ImportError:
            pass

        # Check if demo_properties is available and add registered_address field
        try:
            from demo_properties.models import Address
            if not hasattr(Vehicle, 'registered_address'):
                Vehicle.add_to_class('registered_address',
                    models.ForeignKey(Address, on_delete=models.CASCADE, null=True, blank=True))
        except ImportError:
            pass

