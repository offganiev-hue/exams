from django.db import models

# Create your models here.

class user(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    age = models.PositiveIntegerField(default=0)
    phone = models.CharField( max_length=50)
    
    def __str__(self):
        return self.first_name
    
    