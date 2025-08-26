from django.shortcuts import render,redirect

from django.views.generic import View,CreateView,UpdateView,ListView,DeleteView,DetailView

from django.urls import reverse_lazy

from user_application.models import User

from product.forms import Add_product_form,ReviewForm

from product.models import ProductModel,Categorymodel,Reviewmodel,Cartitem,Cart

from django.utils.decorators import method_decorator

def is_user(fn):

    def wrapper(request,**kwargs):

        id = kwargs.get("pk")

        data = User.objects.get(id = id)

        if data.id == request.user:

            return fn(request,**kwargs)
        
        return redirect("login")
    
    return wrapper

def user_login(fn):

    def wrapper(request,**kwargs):

        if not request.user.is_authenticated:

            return redirect("login")
        
        else :

            return fn(request,**kwargs)
        
    return wrapper


class Add_category(CreateView):

    model = Categorymodel

    template_name = "add_category.html"

    fields = "__all__"

    success_url = reverse_lazy("register")

class CategoryUpdateView(UpdateView):

    model = Categorymodel

    template_name = "category_update.html"

    fields = "__all__"

    success_url = reverse_lazy("register")


class Category_listView(ListView):

    model = Categorymodel

    template_name = "categorylist.html"

    context_object_name = "data"

    success_url = reverse_lazy("register")

class Category_deleteView(DeleteView):

    model = Categorymodel

    template_name = "categorymodel_confirm_delete.html"

    success_url = reverse_lazy("register")

class CategorydetailView(DetailView):

    model = Categorymodel

    template_name = "category_detail.html"

    context_object_name = "data"

    success_url = reverse_lazy("register")


class Add_productView(CreateView):

    model = ProductModel

    template_name = "add_product.html"

    form_class = Add_product_form

    success_url = reverse_lazy("register")


class Product_updateView(UpdateView):

    model = ProductModel

    template_name = "product_update.html"

    fields = ["name","description","price","stock","category","image"]

    success_url = reverse_lazy("register")



class Product_deleteView(DeleteView):

    model = ProductModel

    template_name = "productmodel_confirm_delete.html"

    success_url = reverse_lazy("register")

class ProductdetailView(DetailView):

    model = ProductModel

    template_name = "product_detail.html"

    context_object_name = "data"

    success_url = reverse_lazy("register")

class Product_listView(ListView):

    model = ProductModel

    template_name = "productlist.html"

    context_object_name = "data"

    success_url = reverse_lazy("register")

class AddreviewView(CreateView):

   def get(self,request,**kwargs):
       
       id = kwargs.get("pk")

       form = ReviewForm

       return render(request,"add_review.html",{"form":form})
    
   def post(self,request,**kwargs):
       
       id = kwargs.get("pk")

       data = ProductModel.objects.get(id=id)

       print(data)

       form = ReviewForm(request.POST)

       if form.is_valid():
           
           Reviewmodel.objects.create(**form.cleaned_data,user=request.user,product=data)
        
       form = ReviewForm

       return redirect("register")

class Reviewdelete(DeleteView):

    model = Reviewmodel

    template_name = "reviewmodel_confirm_delete.html"

    success_url = reverse_lazy("register")

class Review_updateView(UpdateView):

    model = Reviewmodel

    template_name = "review_update.html"

    fields = ["review","rating"]

    success_url = reverse_lazy("register")

class AdditemCart(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        item = ProductModel.objects.get(id=id)

        if item.stock > 0 :

         cart = Cart.objects.get(cart=request.user)

         Cartitem.objects.create(cart = cart,cart_item = item)

         print(cart.total_price)

        return redirect("register")

class Cartitemlist(View):
    
   def get(self,request):
       
       cart = Cart.objects.get(cart=request.user)
       
       data = Cartitem.objects.filter(cart=cart)

       list = []

       for i in data:
           
           subtotal = i.cart_item.price * i.quantity 

           list.append(subtotal)

       c_items = zip(data,list)

       print(c_items)

       print(cart.total_price)
       
       return render(request,"cartlist.html",{"c_items":c_items,"total_price":cart.total_price})
 
class Cartupdate(View):

    def post(self,request,**kwargs):

        id = kwargs.get("pk")

        new_quantity = int(request.POST.get("quantity"))

        print(request.POST.get("quantity"))

        data = Cartitem.objects.get(id = id)

        if data.quantity  > data.cart_item.stock:

            data.quantity = data.cart_item.stock

            data.save()

        else :

            data.quantity = new_quantity

            data.save()

        return redirect("cartlist")
    

class Cartdelete(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        cart = Cartitem.objects.get(cart=request.user)

        data = Cartitem.objects.get(id=id,cart=cart)

        print(data)

        if data:
            
            data.delete()

            print("deleted successfully")

        return redirect("cartlist")
    



       



