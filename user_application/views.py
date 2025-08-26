from django.shortcuts import render,redirect

from django.views.generic import View

from user_application.models import User

from user_application.forms import UserregisterForm,LoginForm,Forgetform,Otpform,Resetform

from django.contrib.auth import authenticate,login,logout

from django.core.mail import send_mail

from product.models import Cart,Categorymodel,ProductModel

from order.models import Order

import random

class UserregisterView(View):

    def get(self,request):

        form = UserregisterForm

        return render(request,"register.html",{"form":form})
    
    def post(self,request):

        form = UserregisterForm(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            user = User.objects.create_user(**form.cleaned_data)

            Cart.objects.create(cart = user)

            Order.objects.create(user = user)

            subject = "welcome mail"

            message = f"Hi You have successfully registered. Welcome to E-Commerce!Happy shopping!"

            from_email = 'jeethuraju75@gmail.com'

            recipient_list = [form.cleaned_data.get('email')]

            send_mail(subject,message,from_email,recipient_list,fail_silently=True)

            return render(request,"register.html",{"form":form})
        
class UserloginView(View):

    def get(self,request):

        form = LoginForm

        return render(request,"login.html",{"form":form})
    
    def post(self,request):

        form = LoginForm(request.POST)

        if form.is_valid():

            user_name = form.cleaned_data.get("username")

            password = form.cleaned_data.get("password")

            user=authenticate(request,username=user_name,password=password)

            if user:

                print("valid credentials")

                login(request,user)

                print(request.user)

                return redirect("home")

            else :

                print("not found")

                return render(request,"login.html",{"form":form})

class Userlogout(View):

    def get(self,request):

        logout(request)

        print(request.user)

        return redirect("login")
    
class Baseview(View):

    def get(self,request):

        data = Categorymodel.objects.all()

        return render(request,"base.html")
    
class Forgetpassword(View):

    def get(self,request):

        form = Forgetform

        return render(request,"forget.html",{"form":form})
    
    def post(self,request):

        username = request.POST.get("username")

        user = User.objects.get(username=username)

        if user :

            otp = random.randint(1000,9999)

            request.session['username'] = user.username

            request.session['otp'] = otp

            send_mail(subject="Reset Password ",message=str(otp),from_email='jeethuraju75@gmail.com',recipient_list=[user.email])

            return redirect('otpverify')
        
class Otp_verify(View):

    def get(self,request):

        form = Otpform

        return render(request,"otp.html",{"form":form})
    
    def post(self,request):

        new_otp = request.POST.get("otp")

        old_otp = request.session.get("otp")

        if str(new_otp) == str(old_otp):

            print("matches")

        return redirect('resetpassword')
    
class Resetpassword(View):

    def get(self,request):

        form = Resetform

        return render(request,"password.html",{"form":form})
    
    def post(self,request):

        n_password = request.POST.get("new_password")

        c_password = request.POST.get("confirm_password")

        if n_password == c_password:

            u_name = request.session.get("username")

            user = User.objects.get(username = u_name)

            user.set_password(n_password)

            user.save()

        return redirect("login")







        





