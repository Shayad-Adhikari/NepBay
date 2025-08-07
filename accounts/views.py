from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import login
from .models import UserProfile, Address
from .forms import UserProfileForm, AddressForm
from orders.models import Order

def register(request):
    """User registration"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome to NepBay!')
            return redirect('products:home')
    else:
        form = UserCreationForm()
    
    context = {
        'form': form,
    }
    return render(request, 'accounts/register.html', context)

@login_required
def profile(request):
    """User profile page"""
    user_orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]
    
    context = {
        'user_orders': user_orders,
    }
    return render(request, 'accounts/profile.html', context)

@login_required
def profile_edit(request):
    """Edit user profile"""
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('accounts:profile')
    else:
        form = UserProfileForm(instance=request.user.profile)
    
    context = {
        'form': form,
    }
    return render(request, 'accounts/profile_edit.html', context)

@login_required
def address_list(request):
    """User's address list"""
    addresses = Address.objects.filter(user=request.user)
    
    context = {
        'addresses': addresses,
    }
    return render(request, 'accounts/address_list.html', context)

@login_required
def address_add(request):
    """Add new address"""
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            address = form.save(commit=False)
            address.user = request.user
            address.save()
            messages.success(request, 'Address added successfully!')
            return redirect('accounts:address_list')
    else:
        form = AddressForm()
    
    context = {
        'form': form,
    }
    return render(request, 'accounts/address_form.html', context)

@login_required
def address_edit(request, pk):
    """Edit address"""
    address = get_object_or_404(Address, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = AddressForm(request.POST, instance=address)
        if form.is_valid():
            form.save()
            messages.success(request, 'Address updated successfully!')
            return redirect('accounts:address_list')
    else:
        form = AddressForm(instance=address)
    
    context = {
        'form': form,
        'address': address,
    }
    return render(request, 'accounts/address_form.html', context)

@login_required
def address_delete(request, pk):
    """Delete address"""
    address = get_object_or_404(Address, pk=pk, user=request.user)
    
    if request.method == 'POST':
        address.delete()
        messages.success(request, 'Address deleted successfully!')
        return redirect('accounts:address_list')
    
    context = {
        'address': address,
    }
    return render(request, 'accounts/address_confirm_delete.html', context)

@login_required
def become_seller(request):
    """Become a seller"""
    if request.user.profile.is_seller:
        messages.info(request, 'You are already a seller!')
        return redirect('accounts:profile')
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.is_seller = True
            profile.save()
            messages.success(request, 'Congratulations! You are now a seller on NepBay!')
            return redirect('accounts:profile')
    else:
        form = UserProfileForm(instance=request.user.profile)
    
    context = {
        'form': form,
    }
    return render(request, 'accounts/become_seller.html', context)

@login_required
def my_orders(request):
    """Redirect to orders list"""
    return redirect('orders:order_list')
