from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=25)
    brand=models.CharField(max_length=25, null=True, blank=True)
    category=models.CharField(max_length=25, null=True, blank=True)
    quantity=models.PositiveIntegerField(default=0)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    description=models.TextField(blank = True, null=True)

    def __str__(self):
        return self.name