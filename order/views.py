from django.shortcuts import render,redirect

from django.views.generic import View

from product.models import ProductModel,Cart,Cartitem

from  order.models import Order,Orderitem,Order_summary

from django.views.decorators.csrf import csrf_exempt

from django.utils.decorators import method_decorator

class Addorderproduct(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        item = ProductModel.objects.get(id=id)
        
        return render(request,"orderpage.html",{"item":item})
    
    def post(self,request,**kwargs):

        id = kwargs.get("pk")

        item = ProductModel.objects.get(id=id)

        quantity = request.POST.get("quantity")

        total = int(quantity) * item.price

        user_id = Order.objects.get(user = request.user)

        Orderitem.objects.create(order_id = user_id,quantity=quantity,item=item,status ="pending")

        return render(request,"orderpage.html",{"total":total})
    

class Addorder_cart(View):

    def get(self,request):

        cart = Cart.objects.get(cart = request.user)

        items = Cartitem.objects.filter(cart=cart)

        total = Cart.total_price

        user = Order.objects.get(user = request.user)

        for i in items :

            Orderitem.objects.create(order_id=user,item = i.cart_item,quantity=i.quantity,status="pending")

        items.delete()

        return render(request,"orderpage.html",{"total":total})
    

class Orderitemlist(View):

    def get(self,request):

        # order = Order.objects.get(user=request.user)

        # data = Orderitem.objects.filter(order_id=order)


        data = Orderitem.objects.filter(order_id = request.user.id,status='pending')

        return render(request,'myitems.html',{"data":data})
    

import razorpay
class Placeorderview(View):

    def get(self,request):
        # authentication in between webserver and razropay
        client = razorpay.Client(auth=("rzp_test_Wdob99Q7Q7hnON", "EJU54aJKWl3pcBVkSLGLC98J"))

        user = request.user

        user = Order.objects.get(user=user)

        order_items = Orderitem.objects.filter(order_id=user,status='pending')

        total = sum(i.quantity * i.item.price for i in order_items)

        new_amount = int(total*100)


        data = client.order.create(data = { 
            "amount":new_amount,
            "currency":"INR"
        })

        print(data)

        # saving the response to model order summary

        summary = Order_summary.objects.create(user=user,order_id=data['id'],total=data['amount'])

        context = {'summary':summary,'orderitems':order_items,'razorpaykey_id':'rzp_test_Wdob99Q7Q7hnON','orderid':data['id'],
                   'amount':data['amount'],'username':'jeethu'
                   }

        return render(request,"payment.html",context)
    

@method_decorator(decorator=csrf_exempt,name="dispatch")
class Paymentsuccess(View):

    def post(self,request):

     print(request.POST)

     user = Order.objects.get(user=request.user)

     summary = Order_summary.objects.filter(user=user,payment_status=False)

     for i in summary:
         
         i.payment_status = True

         i.save()

     items = Orderitem.objects.filter(order_id = user,status='pending')

     for i in items:
             
             i.status = "completed"

             i.save()



     return render(request,"payment.html")
    
    # <QueryDict: {'razorpay_payment_id': ['pay_QGvKT3d9cn0RI2'], 'razorpay_order_id': ['order_QGvKIyfDn2kato'], 'razorpay_signature': ['208683aa1f3376c77ef9f5ee8392f036b059959889ca72995014cdd1aceabcd2']}>


       





