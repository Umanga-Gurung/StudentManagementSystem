from django.contrib import admin
from django.urls import path
from django.urls import include
from account import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
]