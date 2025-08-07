from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    # Payment processing
    path('process/<str:order_number>/', views.process_payment, name='process_payment'),
    path('success/<str:payment_id>/', views.payment_success, name='payment_success'),
    path('failed/<str:payment_id>/', views.payment_failed, name='payment_failed'),
    
    # Payment methods
    path('methods/', views.payment_methods, name='payment_methods'),
    
    # Payment history
    path('history/', views.payment_history, name='payment_history'),
    path('payment/<str:payment_id>/', views.payment_detail, name='payment_detail'),
] 