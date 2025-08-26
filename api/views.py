from django.shortcuts import render

from rest_framework.views import APIView

from api.serializers import Userserializer,Addcartserializer

from user_application.models import User

from rest_framework.response import Response

from rest_framework import status

from product.models import Cart,ProductModel,Cartitem

from rest_framework.permissions import IsAuthenticated


class UserRegisterApi(APIView):

    def post(self,request):

        serializer = Userserializer(data = request.data)

        if serializer.is_valid():

            user = User.objects.create_user(**serializer.data)

            Cart.objects.create(cart = user)

            return Response({"message":"user added succesfully"},status=status.HTTP_201_CREATED)
        
        return Response({"message":"not created"},status=status.HTTP_401_UNAUTHORIZED)
    

class AddtocartApiview(APIView):

    permission_classes = [IsAuthenticated]

    def post(self,request):

        serializer = Addcartserializer(data=request.data)

        if serializer.is_valid():

            product_id = serializer.validated_data.get('cart_item')

            quantity = serializer.validated_data.get('quantity')

            cart = Cart.objects.get(cart = request.user)

            product = ProductModel.objects.get(id = product_id)

            Cartitem.objects.create(cart = cart,cart_item = product,quantity=quantity)

            return Response({"messgae":"added successfully"})
        
        return Response({'message':'not added'})




