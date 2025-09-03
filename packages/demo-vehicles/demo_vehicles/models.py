from django.db import models


class Vehicle(models.Model):
    VEHICLE_TYPES = [
        ('car', 'Car'),
        ('truck', 'Truck'),
        ('motorcycle', 'Motorcycle'),
        ('bicycle', 'Bicycle'),
        ('boat', 'Boat'),
        ('aircraft', 'Aircraft'),
    ]
    
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPES, default='car')
    color = models.CharField(max_length=50, blank=True)
    license_plate = models.CharField(max_length=20, blank=True)
    
    def __str__(self):
        return f"{self.year} {self.make} {self.model}"
    
    class Meta:
        verbose_name_plural = "Vehicles"

