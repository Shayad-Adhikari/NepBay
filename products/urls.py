from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('test/', views.test_view, name='test'), # Temporary test view
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('categories/', views.category_list, name='categories'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('search/', views.search, name='search'),
    
    # Seller dashboard
    path('seller/dashboard/', views.seller_dashboard, name='seller_dashboard'),
    path('seller/products/', views.seller_products, name='seller_products'),
    path('seller/product/add/', views.product_add, name='product_add'),
    path('seller/product/<int:pk>/edit/', views.product_edit, name='product_edit'),
    path('seller/product/<int:pk>/delete/', views.product_delete, name='product_delete'),
    
    # Product reviews
    path('product/<slug:slug>/review/', views.add_review, name='add_review'),
    
    # Wishlist
    path('wishlist/', views.wishlist, name='wishlist'),
    path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:product_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
    
    # Static pages
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    
    # Auction URLs
    path('auctions/', views.auction_list, name='auction_list'),
    path('auction/<slug:slug>/', views.auction_detail, name='auction_detail'),
    path('auction-categories/', views.auction_category_list, name='auction_categories'),
    path('auction-category/<slug:slug>/', views.auction_category_detail, name='auction_category_detail'),
    path('auction-search/', views.auction_search, name='auction_search'),
    
    # Auction bidding
    path('auction/<slug:slug>/bid/', views.place_bid, name='place_bid'),
    path('auction/<slug:slug>/auto-bid/', views.setup_auto_bid, name='setup_auto_bid'),
    
    # Seller auction dashboard
    path('seller/auctions/', views.seller_auctions, name='seller_auctions'),
    path('seller/auction/add/', views.auction_add, name='auction_add'),
    path('seller/auction/<int:pk>/edit/', views.auction_edit, name='auction_edit'),
    path('seller/auction/<int:pk>/delete/', views.auction_delete, name='auction_delete'),
    path('seller/auction/<int:pk>/manage/', views.auction_manage, name='auction_manage'),
    
    # User auction activity
    path('my-bids/', views.my_bids, name='my_bids'),
    path('my-auctions/', views.my_auctions, name='my_auctions'),
    path('watchlist/', views.watchlist, name='watchlist'),
    path('watchlist/add/<int:auction_id>/', views.add_to_watchlist, name='add_to_watchlist'),
    path('watchlist/remove/<int:auction_id>/', views.remove_from_watchlist, name='remove_from_watchlist'),
] 