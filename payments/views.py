from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Payment, PaymentMethod
from orders.models import Order

@login_required
def process_payment(request, order_number):
    """Process payment for an order"""
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    
    if order.payment_status == 'paid':
        messages.info(request, 'This order has already been paid.')
        return redirect('orders:order_detail', order_number=order_number)
    
    payment_methods = PaymentMethod.objects.filter(is_active=True)
    
    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')
        amount = request.POST.get('amount')
        
        if payment_method and amount:
            # Create payment record
            payment = Payment.objects.create(
                order=order,
                user=request.user,
                amount=amount,
                payment_method=payment_method,
                status='pending'
            )
            
            # Redirect to payment gateway (placeholder for now)
            if payment_method == 'esewa':
                return redirect('payments:payment_success', payment_id=payment.payment_id)
            elif payment_method == 'khalti':
                return redirect('payments:payment_success', payment_id=payment.payment_id)
            elif payment_method == 'cod':
                payment.status = 'completed'
                payment.save()
                order.payment_status = 'paid'
                order.status = 'confirmed'
                order.save()
                messages.success(request, 'Order placed successfully! Payment will be collected on delivery.')
                return redirect('orders:order_detail', order_number=order_number)
            else:
                return redirect('payments:payment_success', payment_id=payment.payment_id)
    
    context = {
        'order': order,
        'payment_methods': payment_methods,
    }
    return render(request, 'payments/process_payment.html', context)

@login_required
def payment_success(request, payment_id):
    """Payment success page"""
    payment = get_object_or_404(Payment, payment_id=payment_id, user=request.user)
    
    # Update payment status
    payment.status = 'completed'
    payment.save()
    
    # Update order status
    order = payment.order
    order.payment_status = 'paid'
    order.status = 'confirmed'
    order.save()
    
    messages.success(request, 'Payment completed successfully!')
    
    context = {
        'payment': payment,
        'order': order,
    }
    return render(request, 'payments/payment_success.html', context)

@login_required
def payment_failed(request, payment_id):
    """Payment failed page"""
    payment = get_object_or_404(Payment, payment_id=payment_id, user=request.user)
    
    # Update payment status
    payment.status = 'failed'
    payment.save()
    
    context = {
        'payment': payment,
    }
    return render(request, 'payments/payment_failed.html', context)

@login_required
def payment_methods(request):
    """Available payment methods"""
    payment_methods = PaymentMethod.objects.filter(is_active=True)
    
    context = {
        'payment_methods': payment_methods,
    }
    return render(request, 'payments/payment_methods.html', context)

@login_required
def payment_history(request):
    """User's payment history"""
    payments = Payment.objects.filter(user=request.user).order_by('-created_at')
    
    context = {
        'payments': payments,
    }
    return render(request, 'payments/payment_history.html', context)

@login_required
def payment_detail(request, payment_id):
    """Payment detail page"""
    payment = get_object_or_404(Payment, payment_id=payment_id, user=request.user)
    
    context = {
        'payment': payment,
    }
    return render(request, 'payments/payment_detail.html', context)
