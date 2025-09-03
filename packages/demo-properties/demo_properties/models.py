from django.db import models


class Address(models.Model):
    street = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100, default='USA')
    
    def __str__(self):
        return f"{self.street}, {self.city}, {self.state} {self.postal_code}"
    
    class Meta:
        verbose_name_plural = "Addresses"

