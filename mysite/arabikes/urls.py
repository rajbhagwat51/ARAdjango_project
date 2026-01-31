from django.contrib import admin
from django.urls import path, include


from .import views

urlpatterns = [
    path('', views.index),
    path('about', views.about),
    path('registration', views.registration,name='registration'),
    path('saveform', views.saveform),
    path('viewcustomer', views.viewcustomer),
    path('deletecid/<int:id>', views.deletecid),
    path('multipledelete', views.multipledelete),
    path('login', views.login,name='login'),
    path('logout', views.logout),
    path('logincheck', views.logincheck),
    path('dashboard', views.dashboard),
    path('fileupload', views.fileupload),
    path('filesave', views.filesave),
    path('form', views.form),

    path('rent-bike/pune/', views.bike_list, name='bike_list'),
    path('check-login/<str:bike_name>/', views.check_login, name='check_login'),
    path('bike/<str:bike_slug>/', views.bike_detail, name='bike_detail'),
]


     


