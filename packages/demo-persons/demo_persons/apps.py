from django.apps import AppConfig


class DemoPersonsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'demo_persons'
    
    def ready(self):
        """Called when Django is fully loaded"""
        # Only run in non-testing environments to avoid duplicate field addition
        import sys
        if 'test' not in sys.argv:
            self._add_conditional_fields()
    
    def _add_conditional_fields(self):
        """Add conditional fields based on available packages"""
        from .models import Person
        
        # Check if demo_properties is available and add address field
        try:
            from demo_properties.models import Address
            if not hasattr(Person, 'address'):
                from django.db import models
                Person.add_to_class('address', 
                    models.ForeignKey(Address, on_delete=models.CASCADE, null=True, blank=True))
        except ImportError:
            # demo_properties not available, continue without it
            pass
        
        # Check if demo_vehicles is available and add vehicles field
        try:
            from demo_vehicles.models import Vehicle
            if not hasattr(Person, 'vehicles'):
                from django.db import models
                Person.add_to_class('vehicles', 
                    models.ManyToManyField(Vehicle, blank=True))
        except ImportError:
            # demo_vehicles not available, continue without it
            pass

