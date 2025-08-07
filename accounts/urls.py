from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    # Authentication
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    
    # Address management
    path('addresses/', views.address_list, name='address_list'),
    path('address/add/', views.address_add, name='address_add'),
    path('address/<int:pk>/edit/', views.address_edit, name='address_edit'),
    path('address/<int:pk>/delete/', views.address_delete, name='address_delete'),
    
    # Seller registration
    path('become-seller/', views.become_seller, name='become_seller'),
    
    # User orders (redirect to orders app)
    path('my-orders/', views.my_orders, name='my_orders'),
] 