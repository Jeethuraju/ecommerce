
from django.urls import path

from api.views import *

from rest_framework_simplejwt.views import TokenObtainPairView,TokenVerifyView

urlpatterns = [

    path('register/',UserRegisterApi.as_view()),
    path('token/',TokenObtainPairView.as_view()),
    path('refresh/token/',TokenVerifyView.as_view()),
    path('addcart/',AddtocartApiview.as_view())
]