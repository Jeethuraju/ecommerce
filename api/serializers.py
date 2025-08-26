
from rest_framework import serializers

from user_application.models import User

from product.models import Cart,Cartitem


class Userserializer(serializers.ModelSerializer):

    class Meta :

        model = User

        fields = ['username','first_name','last_name','email','password']

class Addcartserializer(serializers.Serializer):

   product_id = serializers.IntegerField()

   quantity = serializers.IntegerField()

