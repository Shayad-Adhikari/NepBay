from django.contrib import admin
from .models import Category, Product, ProductImage, ProductReview, Wishlist, AuctionCategory, Auction, AuctionImage, Bid

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

class ProductReviewInline(admin.TabularInline):
    model = ProductReview
    extra = 0
    readonly_fields = ['created_at']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_active']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'seller', 'category', 'price', 'stock_quantity', 'is_active', 'is_featured', 'is_bestseller', 'views_count']
    list_filter = ['is_active', 'is_featured', 'is_bestseller', 'condition', 'category', 'created_at']
    search_fields = ['name', 'description', 'sku', 'seller__username']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_active', 'is_featured', 'is_bestseller']
    readonly_fields = ['sku', 'views_count', 'created_at', 'updated_at']
    inlines = [ProductImageInline, ProductReviewInline]
    fieldsets = (
        ('Basic Information', {
            'fields': ('seller', 'category', 'name', 'slug', 'description', 'short_description')
        }),
        ('Pricing & Stock', {
            'fields': ('price', 'original_price', 'stock_quantity', 'condition')
        }),
        ('Product Details', {
            'fields': ('brand', 'model', 'sku', 'weight', 'dimensions')
        }),
        ('Status & Visibility', {
            'fields': ('is_active', 'is_featured', 'is_bestseller', 'views_count')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'image', 'is_primary', 'order', 'created_at']
    list_filter = ['is_primary', 'created_at']
    search_fields = ['product__name', 'alt_text']
    list_editable = ['is_primary', 'order']

@admin.register(ProductReview)
class ProductReviewAdmin(admin.ModelAdmin):
    list_display = ['product', 'user', 'rating', 'title', 'is_verified_purchase', 'created_at']
    list_filter = ['rating', 'is_verified_purchase', 'created_at']
    search_fields = ['product__name', 'user__username', 'title', 'comment']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ['user', 'product', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'product__name']
    readonly_fields = ['created_at']

class AuctionImageInline(admin.TabularInline):
    model = AuctionImage
    extra = 1

class BidInline(admin.TabularInline):
    model = Bid
    extra = 0
    readonly_fields = ['created_at']

@admin.register(AuctionCategory)
class AuctionCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_active']

@admin.register(Auction)
class AuctionAdmin(admin.ModelAdmin):
    list_display = ['title', 'seller', 'category', 'starting_bid', 'current_bid', 'status', 'end_time', 'total_bids', 'is_featured']
    list_filter = ['status', 'is_featured', 'category', 'start_time', 'end_time', 'created_at']
    search_fields = ['title', 'description', 'seller__username', 'category__name']
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['status', 'is_featured']
    readonly_fields = ['current_bid', 'total_bids', 'views_count', 'created_at', 'updated_at']
    inlines = [AuctionImageInline, BidInline]
    fieldsets = (
        ('Basic Information', {
            'fields': ('seller', 'category', 'title', 'slug', 'description', 'short_description')
        }),
        ('Bidding Details', {
            'fields': ('starting_bid', 'reserve_price', 'buy_now_price', 'current_bid', 'min_bid_increment')
        }),
        ('Auction Schedule', {
            'fields': ('start_time', 'end_time', 'status')
        }),
        ('Statistics', {
            'fields': ('total_bids', 'views_count', 'is_featured'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(AuctionImage)
class AuctionImageAdmin(admin.ModelAdmin):
    list_display = ['auction', 'image', 'is_primary', 'order', 'created_at']
    list_filter = ['is_primary', 'created_at']
    search_fields = ['auction__title', 'alt_text']
    list_editable = ['is_primary', 'order']

@admin.register(Bid)
class BidAdmin(admin.ModelAdmin):
    list_display = ['auction', 'bidder', 'amount', 'is_auto_bid', 'created_at']
    list_filter = ['is_auto_bid', 'created_at']
    search_fields = ['auction__title', 'bidder__username']
    readonly_fields = ['created_at']
    fieldsets = (
        ('Bid Information', {
            'fields': ('auction', 'bidder', 'amount')
        }),
        ('Auto Bidding', {
            'fields': ('is_auto_bid', 'max_auto_bid'),
            'classes': ('collapse',)
        }),
        ('Timestamp', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
