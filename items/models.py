
from django.db import models

class Item(models.Model):

    TYPE_CHOICES = [
        ('Veg', 'Veg'),
        ('Non-Veg', 'Non-Veg'),
    ]

    item_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES
    )
    description = models.TextField()

    def __str__(self):
        return self.item_name