from django.db import models

from user_application.models import User

from product.models import ProductModel



class Order(models.Model):

    user = models.OneToOneField(User,on_delete=models.CASCADE)

    created_date = models.DateField(auto_now_add=True)




class Orderitem(models.Model):

    order_id = models.ForeignKey(Order,on_delete=models.CASCADE)

    item = models.ForeignKey(ProductModel,on_delete=models.CASCADE)

    quantity = models.IntegerField(default=1)

    status = models.CharField(max_length=150,choices=[('pending','pending'),('completed','completed'),('cancelled','cancelled')])

class Order_summary(models.Model):

    

    user = models.ForeignKey(Order,on_delete=models.CASCADE,null=True)

    order_id = models.CharField(max_length=100)

    payment_status = models.BooleanField(default=False)

    payment_id = models.CharField(max_length=100,null=True,blank=True)

    total = models.FloatField()

    date = models.DateField(auto_now_add=True)




