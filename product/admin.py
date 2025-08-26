from django.contrib import admin


from product.models import ProductModel,Categorymodel

admin.site.register(Categorymodel)

admin.site.register(ProductModel)