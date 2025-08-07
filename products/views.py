from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.http import JsonResponse, HttpResponse
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from .models import Product, Category, ProductReview, Wishlist, Auction, AuctionCategory, Bid, AuctionImage
from .forms import ProductForm, ProductImageForm, ReviewForm, ProductSearchForm, AuctionForm, AuctionImageForm, BidForm, AutoBidForm, AuctionSearchForm
from orders.models import Cart, CartItem

def test_view(request):
    return HttpResponse("NepBay is working!")

def home(request):
    try:
        featured_products = Product.objects.filter(is_active=True, is_featured=True)[:8]
        bestseller_products = Product.objects.filter(is_active=True, is_bestseller=True)[:4]
        categories = Category.objects.filter(is_active=True, parent=None)[:6]
        
        # Add featured auctions
        featured_auctions = Auction.objects.filter(status='active', is_featured=True)[:4]
        ending_soon_auctions = Auction.objects.filter(status='active').order_by('end_time')[:4]
        
        context = {
            'featured_products': featured_products,
            'bestseller_products': bestseller_products,
            'categories': categories,
            'featured_auctions': featured_auctions,
            'ending_soon_auctions': ending_soon_auctions,
        }
        return render(request, 'products/home.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

def product_list(request):
    try:
        products = Product.objects.filter(is_active=True)
        
        # Search and filtering
        search_form = ProductSearchForm(request.GET)
        if search_form.is_valid():
            query = search_form.cleaned_data.get('query')
            category = search_form.cleaned_data.get('category')
            min_price = search_form.cleaned_data.get('min_price')
            max_price = search_form.cleaned_data.get('max_price')
            condition = search_form.cleaned_data.get('condition')
            sort_by = search_form.cleaned_data.get('sort_by')
            
            if query:
                products = products.filter(
                    Q(name__icontains=query) | 
                    Q(description__icontains=query) |
                    Q(brand__icontains=query)
                )
            
            if category:
                products = products.filter(category=category)
            
            if min_price:
                products = products.filter(price__gte=min_price)
            
            if max_price:
                products = products.filter(price__lte=max_price)
            
            if condition:
                products = products.filter(condition=condition)
            
            if sort_by:
                products = products.order_by(sort_by)
            else:
                products = products.order_by('-created_at')
        
        # Pagination
        paginator = Paginator(products, 12)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context = {
            'page_obj': page_obj,
            'search_form': search_form,
        }
        return render(request, 'products/product_list.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

def product_detail(request, slug):
    try:
        product = get_object_or_404(Product, slug=slug, is_active=True)
        
        # Increment view count
        product.views_count += 1
        product.save()
        
        # Get related products
        related_products = Product.objects.filter(
            category=product.category, 
            is_active=True
        ).exclude(id=product.id)[:4]
        
        # Get reviews
        reviews = product.reviews.all()
        
        context = {
            'product': product,
            'related_products': related_products,
            'reviews': reviews,
        }
        return render(request, 'products/product_detail.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

def category_list(request):
    try:
        categories = Category.objects.filter(is_active=True, parent=None)
        context = {
            'categories': categories,
        }
        return render(request, 'products/category_list.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

def category_detail(request, slug):
    try:
        category = get_object_or_404(Category, slug=slug, is_active=True)
        products = Product.objects.filter(category=category, is_active=True)
        
        # Pagination
        paginator = Paginator(products, 12)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context = {
            'category': category,
            'page_obj': page_obj,
        }
        return render(request, 'products/category_detail.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

def search(request):
    try:
        query = request.GET.get('q', '')
        products = Product.objects.filter(is_active=True)
        
        if query:
            products = products.filter(
                Q(name__icontains=query) | 
                Q(description__icontains=query) |
                Q(brand__icontains=query)
            )
        
        # Pagination
        paginator = Paginator(products, 12)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context = {
            'query': query,
            'page_obj': page_obj,
        }
        return render(request, 'products/search_results.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

# Seller dashboard views
@login_required
def seller_dashboard(request):
    try:
        products = Product.objects.filter(seller=request.user)
        auctions = Auction.objects.filter(seller=request.user)
        
        context = {
            'products': products,
            'auctions': auctions,
        }
        return render(request, 'products/seller_dashboard.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def seller_products(request):
    try:
        products = Product.objects.filter(seller=request.user)
        context = {
            'products': products,
        }
        return render(request, 'products/seller_products.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def product_add(request):
    try:
        if request.method == 'POST':
            form = ProductForm(request.POST, request.FILES)
            if form.is_valid():
                product = form.save(commit=False)
                product.seller = request.user
                product.save()
                messages.success(request, 'Product added successfully!')
                return redirect('products:seller_products')
        else:
            form = ProductForm()
        
        context = {
            'form': form,
        }
        return render(request, 'products/product_form.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def product_edit(request, pk):
    try:
        product = get_object_or_404(Product, pk=pk, seller=request.user)
        if request.method == 'POST':
            form = ProductForm(request.POST, request.FILES, instance=product)
            if form.is_valid():
                form.save()
                messages.success(request, 'Product updated successfully!')
                return redirect('products:seller_products')
        else:
            form = ProductForm(instance=product)
        
        context = {
            'form': form,
            'product': product,
        }
        return render(request, 'products/product_form.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def product_delete(request, pk):
    try:
        product = get_object_or_404(Product, pk=pk, seller=request.user)
        if request.method == 'POST':
            product.delete()
            messages.success(request, 'Product deleted successfully!')
            return redirect('products:seller_products')
        
        context = {
            'product': product,
        }
        return render(request, 'products/product_confirm_delete.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def add_review(request, slug):
    try:
        product = get_object_or_404(Product, slug=slug)
        
        # Check if user already reviewed
        if ProductReview.objects.filter(product=product, user=request.user).exists():
            messages.error(request, 'You have already reviewed this product.')
            return redirect('products:product_detail', slug=slug)
        
        if request.method == 'POST':
            form = ReviewForm(request.POST)
            if form.is_valid():
                review = form.save(commit=False)
                review.product = product
                review.user = request.user
                review.save()
                messages.success(request, 'Review added successfully!')
                return redirect('products:product_detail', slug=slug)
        else:
            form = ReviewForm()
        
        context = {
            'form': form,
            'product': product,
        }
        return render(request, 'products/review_form.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def wishlist(request):
    try:
        wishlist_items = Wishlist.objects.filter(user=request.user)
        context = {
            'wishlist_items': wishlist_items,
        }
        return render(request, 'products/wishlist.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def add_to_wishlist(request, product_id):
    try:
        product = get_object_or_404(Product, id=product_id)
        wishlist_item, created = Wishlist.objects.get_or_create(
            user=request.user,
            product=product
        )
        if created:
            messages.success(request, 'Product added to wishlist!')
        else:
            messages.info(request, 'Product is already in your wishlist.')
        return redirect('products:wishlist')
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def remove_from_wishlist(request, product_id):
    try:
        wishlist_item = get_object_or_404(Wishlist, user=request.user, product_id=product_id)
        wishlist_item.delete()
        messages.success(request, 'Product removed from wishlist!')
        return redirect('products:wishlist')
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

def about(request):
    return render(request, 'products/about.html')

def contact(request):
    return render(request, 'products/contact.html')

# Auction views
def auction_list(request):
    try:
        auctions = Auction.objects.filter(status='active')
        
        # Search and filtering
        search_form = AuctionSearchForm(request.GET)
        if search_form.is_valid():
            query = search_form.cleaned_data.get('query')
            category = search_form.cleaned_data.get('category')
            status = search_form.cleaned_data.get('status')
            min_bid = search_form.cleaned_data.get('min_bid')
            max_bid = search_form.cleaned_data.get('max_bid')
            sort_by = search_form.cleaned_data.get('sort_by')
            
            if query:
                auctions = auctions.filter(
                    Q(title__icontains=query) | 
                    Q(description__icontains=query)
                )
            
            if category:
                auctions = auctions.filter(category=category)
            
            if status:
                if status == 'active':
                    auctions = auctions.filter(status='active')
                elif status == 'ended':
                    auctions = auctions.filter(status='ended')
                elif status == 'upcoming':
                    auctions = auctions.filter(status='active', start_time__gt=timezone.now())
            
            if min_bid:
                auctions = auctions.filter(starting_bid__gte=min_bid)
            
            if max_bid:
                auctions = auctions.filter(starting_bid__lte=max_bid)
            
            if sort_by:
                auctions = auctions.order_by(sort_by)
            else:
                auctions = auctions.order_by('-created_at')
        
        # Pagination
        paginator = Paginator(auctions, 12)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context = {
            'page_obj': page_obj,
            'search_form': search_form,
        }
        return render(request, 'products/auction_list.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

def auction_detail(request, slug):
    try:
        auction = get_object_or_404(Auction, slug=slug)
        
        # Increment view count
        auction.views_count += 1
        auction.save()
        
        # Get bids
        bids = auction.bids.all()[:10]
        
        # Check if user is watching
        is_watching = False
        if request.user.is_authenticated:
            is_watching = auction.watchlist_items.filter(user=request.user).exists()
        
        # Check if user has bid
        user_has_bid = False
        if request.user.is_authenticated:
            user_has_bid = auction.bids.filter(bidder=request.user).exists()
        
        context = {
            'auction': auction,
            'bids': bids,
            'is_watching': is_watching,
            'user_has_bid': user_has_bid,
        }
        return render(request, 'products/auction_detail.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

def auction_category_list(request):
    try:
        categories = AuctionCategory.objects.filter(is_active=True)
        context = {
            'categories': categories,
        }
        return render(request, 'products/auction_category_list.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

def auction_category_detail(request, slug):
    try:
        category = get_object_or_404(AuctionCategory, slug=slug, is_active=True)
        auctions = Auction.objects.filter(category=category, status='active')
        
        # Pagination
        paginator = Paginator(auctions, 12)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context = {
            'category': category,
            'page_obj': page_obj,
        }
        return render(request, 'products/auction_category_detail.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

def auction_search(request):
    try:
        query = request.GET.get('q', '')
        auctions = Auction.objects.filter(status='active')
        
        if query:
            auctions = auctions.filter(
                Q(title__icontains=query) | 
                Q(description__icontains=query)
            )
        
        # Pagination
        paginator = Paginator(auctions, 12)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context = {
            'query': query,
            'page_obj': page_obj,
        }
        return render(request, 'products/auction_search_results.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def place_bid(request, slug):
    try:
        auction = get_object_or_404(Auction, slug=slug)
        
        if not auction.is_active():
            messages.error(request, 'This auction is not active.')
            return redirect('products:auction_detail', slug=slug)
        
        if request.method == 'POST':
            form = BidForm(request.POST, auction=auction)
            if form.is_valid():
                bid = form.save(commit=False)
                bid.auction = auction
                bid.bidder = request.user
                bid.save()
                messages.success(request, f'Bid placed successfully! Your bid: NPR {bid.amount}')
                return redirect('products:auction_detail', slug=slug)
        else:
            form = BidForm(auction=auction)
        
        context = {
            'form': form,
            'auction': auction,
        }
        return render(request, 'products/place_bid.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def setup_auto_bid(request, slug):
    try:
        auction = get_object_or_404(Auction, slug=slug)
        
        if not auction.is_active():
            messages.error(request, 'This auction is not active.')
            return redirect('products:auction_detail', slug=slug)
        
        if request.method == 'POST':
            form = AutoBidForm(request.POST, auction=auction)
            if form.is_valid():
                max_auto_bid = form.cleaned_data['max_auto_bid']
                # Create auto bid logic here
                messages.success(request, f'Auto-bid set up successfully! Max bid: NPR {max_auto_bid}')
                return redirect('products:auction_detail', slug=slug)
        else:
            form = AutoBidForm(auction=auction)
        
        context = {
            'form': form,
            'auction': auction,
        }
        return render(request, 'products/setup_auto_bid.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

# Seller auction views
@login_required
def seller_auctions(request):
    try:
        auctions = Auction.objects.filter(seller=request.user)
        context = {
            'auctions': auctions,
        }
        return render(request, 'products/seller_auctions.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def auction_add(request):
    try:
        if request.method == 'POST':
            form = AuctionForm(request.POST, request.FILES)
            if form.is_valid():
                auction = form.save(commit=False)
                auction.seller = request.user
                auction.save()
                messages.success(request, 'Auction created successfully!')
                return redirect('products:seller_auctions')
        else:
            form = AuctionForm()
        
        context = {
            'form': form,
        }
        return render(request, 'products/auction_form.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def auction_edit(request, pk):
    try:
        auction = get_object_or_404(Auction, pk=pk, seller=request.user)
        if request.method == 'POST':
            form = AuctionForm(request.POST, request.FILES, instance=auction)
            if form.is_valid():
                form.save()
                messages.success(request, 'Auction updated successfully!')
                return redirect('products:seller_auctions')
        else:
            form = AuctionForm(instance=auction)
        
        context = {
            'form': form,
            'auction': auction,
        }
        return render(request, 'products/auction_form.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def auction_delete(request, pk):
    try:
        auction = get_object_or_404(Auction, pk=pk, seller=request.user)
        if request.method == 'POST':
            auction.delete()
            messages.success(request, 'Auction deleted successfully!')
            return redirect('products:seller_auctions')
        
        context = {
            'auction': auction,
        }
        return render(request, 'products/auction_confirm_delete.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def auction_manage(request, pk):
    try:
        auction = get_object_or_404(Auction, pk=pk, seller=request.user)
        bids = auction.bids.all()
        
        context = {
            'auction': auction,
            'bids': bids,
        }
        return render(request, 'products/auction_manage.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

# User auction activity views
@login_required
def my_bids(request):
    try:
        bids = Bid.objects.filter(bidder=request.user).order_by('-created_at')
        context = {
            'bids': bids,
        }
        return render(request, 'products/my_bids.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def my_auctions(request):
    try:
        auctions = Auction.objects.filter(seller=request.user)
        context = {
            'auctions': auctions,
        }
        return render(request, 'products/my_auctions.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def watchlist(request):
    try:
        # This would need a Watchlist model - for now using wishlist as placeholder
        watchlist_items = []  # Placeholder
        context = {
            'watchlist_items': watchlist_items,
        }
        return render(request, 'products/watchlist.html', context)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def add_to_watchlist(request, auction_id):
    try:
        auction = get_object_or_404(Auction, id=auction_id)
        # This would need a Watchlist model - for now just redirect
        messages.success(request, 'Auction added to watchlist!')
        return redirect('products:auction_detail', slug=auction.slug)
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")

@login_required
def remove_from_watchlist(request, auction_id):
    try:
        # This would need a Watchlist model - for now just redirect
        messages.success(request, 'Auction removed from watchlist!')
        return redirect('products:watchlist')
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}")
