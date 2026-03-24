from django.urls import path
from . import views   

urlpatterns = [
    # Root sends user to signup first
    path('', views.signup_page, name='signup'), 
    
    path('signup/', views.signup_page, name='signup'),
    path('login/', views.login_page, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('cart/', views.cart_page, name='cart'),
    path('payment/', views.payment_page, name='payment'),
    path('logout/', views.logout_page, name='logout'),
]