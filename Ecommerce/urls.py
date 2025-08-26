"""
URL configuration for Ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from user_application import views
from user_application.views import *
from product.views import *
from order.views import *

def redirect_home(request):

    return redirect("home")


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',redirect_home),
    path('Ecommerce',Baseview.as_view(),name='home'),
    path('user_registration/register',views.UserregisterView.as_view(),name="register"),
    path('user_registration/login',views.UserloginView.as_view(),name='login'),
    path('product/add_category',Add_category.as_view(),name='addcategory'),
    path('product/update_category/<int:pk>',CategoryUpdateView.as_view(),name="updatecategory"),
    path('product/add_product/',Add_productView.as_view(),name="addproduct"),
    path('product/category_list/',Category_listView.as_view(),name="categorylist"),
    path('product/update_product/<int:pk>/',Product_updateView.as_view(),name='productupdate'),
    path('product/delete_product/<int:pk>/',Product_deleteView.as_view(),name="productdelete"),
    path('product/delete_category/<int:pk>/',Category_deleteView.as_view(),name="deletecategory"),
    path('product/product_detail/<int:pk>/',ProductdetailView.as_view(),name="productdetail"),
    path('product/category_detail/<int:pk>/',CategorydetailView.as_view(),name='categorydetail'),
    path('user_registration/logout',Userlogout.as_view(),name='logout'),
    path('product/product_list/',Product_listView.as_view(),name='productlist'),
    path('product/add_review/<int:pk>/',AddreviewView.as_view(),name='addreview'),
    path('product/delete_review/<int:pk>',Reviewdelete.as_view(),name='deletereview'),
    path('product/update_review/<int:pk>/',Review_updateView.as_view(),name='reviewupdate'),
    path('product/add_cart/<int:pk>/',AdditemCart.as_view(),name="add_cart"),
    path('product/cart_list/',Cartitemlist.as_view(),name="cartlist"),
    path('product/update_cart/<int:pk>',Cartupdate.as_view(),name='updatecart'),
    path('product/delete_cart/<int:pk>/',Cartdelete.as_view(),name='deletecart'),
    path('order/orderproduct/<int:pk>/',Addorderproduct.as_view(),name='orderproduct'),
    path('order/ordercart/',Addorder_cart.as_view(),name="ordercart"),
    path('user_registration/forgetpassword/',Forgetpassword.as_view(),name='forgetpasssword'),
    path('user_registration/otfverify/',Otp_verify.as_view(),name="otpverify"),
    path('user/registration/resetpassword/',Resetpassword.as_view(),name="resetpassword"),
    path('order/orderitemlist/',Orderitemlist.as_view(),name="orderitemlist"),
    path('order/placeorder/',Placeorderview.as_view(),name='placeorder'),
    path('order/paymentsuccess/',Paymentsuccess.as_view(),name='paymentsuccess'),
    path('api/',include('api.urls'))
]


#ocaq gaxa yobi hngs