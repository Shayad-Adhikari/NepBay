from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from .models import Cart, CartItem, Order, OrderItem
from products.models import Product
from accounts.models import Address
import json

@login_required
def cart_view(request):
    """View shopping cart"""
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.all()
    
    context = {
        'cart_items': cart_items,
        'cart': cart,
    }
    return render(request, 'orders/cart.html', context)

@login_required
@require_POST
def add_to_cart(request, product_id):
    """Add product to cart"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    
    if not product.is_in_stock():
        return JsonResponse({'success': False, 'message': 'Product is out of stock'})
    
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': 1}
    )
    
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    
    return JsonResponse({
        'success': True,
        'cart_count': cart.get_total_items(),
        'message': f'{product.name} added to cart'
    })

@login_required
@require_POST
def update_cart_item(request, item_id):
    """Update cart item quantity"""
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    
    try:
        data = json.loads(request.body)
        quantity = int(data.get('quantity', 1))
        
        if quantity <= 0:
            cart_item.delete()
        else:
            cart_item.quantity = min(quantity, cart_item.product.stock_quantity)
            cart_item.save()
        
        return JsonResponse({
            'success': True,
            'cart_count': cart_item.cart.get_total_items(),
            'total_price': cart_item.cart.get_total_price()
        })
    except (ValueError, KeyError):
        return JsonResponse({'success': False, 'message': 'Invalid quantity'})

@login_required
@require_POST
def remove_from_cart(request, item_id):
    """Remove item from cart"""
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.delete()
    
    return JsonResponse({
        'success': True,
        'cart_count': cart_item.cart.get_total_items(),
        'total_price': cart_item.cart.get_total_price()
    })

@login_required
@require_POST
def clear_cart(request):
    """Clear entire cart"""
    cart = get_object_or_404(Cart, user=request.user)
    cart.clear()
    
    messages.success(request, 'Cart cleared successfully!')
    return redirect('orders:cart')

@login_required
def checkout(request):
    """Checkout page"""
    cart = get_object_or_404(Cart, user=request.user)
    cart_items = cart.items.all()
    
    if not cart_items.exists():
        messages.warning(request, 'Your cart is empty!')
        return redirect('orders:cart')
    
    # Get user addresses
    addresses = Address.objects.filter(user=request.user)
    
    context = {
        'cart': cart,
        'cart_items': cart_items,
        'addresses': addresses,
    }
    return render(request, 'orders/checkout.html', context)

@login_required
@require_POST
def process_checkout(request):
    """Process checkout and create order"""
    cart = get_object_or_404(Cart, user=request.user)
    cart_items = cart.items.all()
    
    if not cart_items.exists():
        return JsonResponse({'success': False, 'message': 'Cart is empty'})
    
    try:
        # Get form data
        data = request.POST
        
        # Create order
        order = Order.objects.create(
            user=request.user,
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            email=data.get('email'),
            phone=data.get('phone'),
            shipping_address=data.get('shipping_address'),
            shipping_city=data.get('shipping_city'),
            shipping_state=data.get('shipping_state'),
            shipping_zip_code=data.get('shipping_zip_code'),
            shipping_country=data.get('shipping_country', 'Nepal'),
            billing_address=data.get('billing_address'),
            billing_city=data.get('billing_city'),
            billing_state=data.get('billing_state'),
            billing_zip_code=data.get('billing_zip_code'),
            billing_country=data.get('billing_country', 'Nepal'),
            notes=data.get('notes', ''),
        )
        
        # Create order items
        for cart_item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                quantity=cart_item.quantity,
                unit_price=cart_item.product.price,
                total_price=cart_item.total_price
            )
        
        # Calculate totals
        order.calculate_totals()
        
        # Clear cart
        cart.clear()
        
        messages.success(request, f'Order {order.order_number} created successfully!')
        return redirect('orders:order_detail', order_number=order.order_number)
        
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)})

@login_required
def order_list(request):
    """User's order history"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    
    context = {
        'orders': orders,
    }
    return render(request, 'orders/order_list.html', context)

@login_required
def order_detail(request, order_number):
    """Order detail page"""
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    
    context = {
        'order': order,
    }
    return render(request, 'orders/order_detail.html', context)

@login_required
@require_POST
def cancel_order(request, order_number):
    """Cancel order"""
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    
    if order.status in ['pending', 'confirmed']:
        order.status = 'cancelled'
        order.save()
        messages.success(request, f'Order {order_number} cancelled successfully!')
    else:
        messages.error(request, 'This order cannot be cancelled.')
    
    return redirect('orders:order_detail', order_number=order_number)

@login_required
def cart_count(request):
    """Get cart count for AJAX requests"""
    cart, created = Cart.objects.get_or_create(user=request.user)
    return JsonResponse({'count': cart.get_total_items()})
