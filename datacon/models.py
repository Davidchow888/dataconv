from django.db import models
import datetime

# Create your models here.
class Product(models.Model):
    code = models.CharField(max_length=10)
    description = models.CharField(max_length=100)
    stock_on_hand = models.IntegerField(default=0)
    launch_date=models.DateField(default=datetime.date.today)
    
    def __str__(self):
        return self.code

class Customer(models.Model):
    code = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    joined_date=models.DateField(default=datetime.date.today)
    
    def __str__(self):
        return self.code

class Salestrx(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.DO_NOTHING)
    product = models.ForeignKey(Product, on_delete=models.DO_NOTHING)
    trx_date=models.DateField(default=datetime.date.today)
    trx_amount=models.FloatField(default=0.0)

    def __str__(self):
        return f'{self.trx_date} | {self.customer.code} - {self.product.code}'