from django.db import models

# Create your models here.
class CarModel(models.Model):
    name = models.CharField(max_length=100)
    manufacturer = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.manufacturer} {self.name}"

class ChipTune(models.Model):
    car = models.ForeignKey(CarModel, on_delete=models.CASCADE)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.car} - {self.price}$"
