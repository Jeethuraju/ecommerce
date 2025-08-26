from django import forms

from product.models import ProductModel,Reviewmodel


class Add_product_form(forms.ModelForm):

    class Meta :

        model = ProductModel

        fields =["name","description","price","stock","category","image"]

class ReviewForm(forms.ModelForm):

    class Meta :

        model = Reviewmodel

        fields = ["rating","review"]

