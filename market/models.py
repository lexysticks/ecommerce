from django.db import models

# Create your models here.
from django.db import models

class Product(models.Model):
    productid = models.AutoField(primary_key=True)  # Explicit primary key
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.PositiveIntegerField()
    image = models.ImageField(upload_to='products/')  # stored inside MEDIA_ROOT/products/

    def __str__(self):
        return self.name
