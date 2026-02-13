from django.db import models

class Product(models.Model):
    product_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=255)
    stocks = models.IntegerField()
    price_unit = models.FloatField()
    tax_percentage = models.FloatField()

    def __str__(self):
        return f"{self.product_id} - {self.name}"