from django.db import models

from user_application.models import User

class Categorymodel(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField()
    
    def __str__(self):
        return self.name

class ProductModel(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField()

    price = models.DecimalField(max_digits=10,decimal_places=2)

    stock = models.PositiveIntegerField()

    category = models.ForeignKey(Categorymodel,on_delete=models.CASCADE)

    image = models.ImageField(upload_to='product_images')

    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Reviewmodel(models.Model):

    product = models.ForeignKey(ProductModel,on_delete=models.CASCADE)

    user = models.ForeignKey(User,on_delete=models.CASCADE)

    rating = models.IntegerField(default=0,choices=[(i,i) for i in range(1,6)])

    review = models.TextField()

    created_data = models.DateField(auto_now_add=True)


class Cart(models.Model):

    cart = models.OneToOneField(User,on_delete=models.CASCADE)

    create_date = models.DateField(auto_now_add=True)

    @property
    def total_price(self):
       return sum(i.cart_item.price * i.quantity for i in self.cartitem_set.all())
    
    

class Cartitem(models.Model):

    cart = models.ForeignKey(Cart,on_delete=models.CASCADE)

    cart_item = models.ForeignKey(ProductModel,on_delete=models.CASCADE)

    quantity = models.PositiveIntegerField(default=1)

    







