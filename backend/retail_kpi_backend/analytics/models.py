from django.db import models
from django.utils import timezone

class Store(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    store_type = models.CharField(max_length=50, choices=[
        ('mall', 'Mall'),
        ('standalone', 'Standalone'),
        ('online', 'Online')
    ])
    created_at = models.DateTimeField(auto_now_add=True)

class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    sku = models.CharField(max_length=50, unique=True)

class Sale(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    sale_date = models.DateTimeField(default=timezone.now)
    customer_id = models.CharField(max_length=100, null=True, blank=True)

class FootTraffic(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE)
    visitor_count = models.IntegerField()
    date = models.DateField()
    hour = models.IntegerField(choices=[(i, f"{i}:00") for i in range(24)])

class Inventory(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    current_stock = models.IntegerField()
    reorder_level = models.IntegerField()
    last_updated = models.DateTimeField(auto_now=True)
