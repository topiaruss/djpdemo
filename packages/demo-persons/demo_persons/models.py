from django.db import models


class Person(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, default="")
    phone = models.CharField(max_length=20, blank=True, default="")
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = "People"
