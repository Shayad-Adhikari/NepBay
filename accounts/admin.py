from django.contrib import admin
from .models import UserProfile, Address

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'get_full_name', 'phone', 'is_seller', 'email_verified', 'created_at']
    list_filter = ['is_seller', 'email_verified', 'phone_verified', 'gender', 'created_at']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'user__email', 'phone']
    readonly_fields = ['account_created', 'created_at', 'updated_at']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'phone', 'gender', 'date_of_birth', 'profile_picture')
        }),
        ('Address Information', {
            'fields': ('address', 'city', 'state', 'zip_code', 'country')
        }),
        ('Preferences', {
            'fields': ('newsletter_subscription', 'email_notifications', 'sms_notifications')
        }),
        ('Seller Information', {
            'fields': ('is_seller', 'shop_name', 'shop_description', 'business_license', 'tax_id'),
            'classes': ('collapse',)
        }),
        ('Account Status', {
            'fields': ('email_verified', 'phone_verified', 'account_created', 'last_login_ip')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_full_name(self, obj):
        return obj.get_full_name()
    get_full_name.short_description = 'Full Name'

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ['user', 'address_type', 'first_name', 'last_name', 'city', 'is_default', 'created_at']
    list_filter = ['address_type', 'is_default', 'country', 'created_at']
    search_fields = ['user__username', 'first_name', 'last_name', 'city', 'state']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('User & Type', {
            'fields': ('user', 'address_type', 'is_default')
        }),
        ('Contact Information', {
            'fields': ('first_name', 'last_name', 'phone')
        }),
        ('Address Details', {
            'fields': ('address_line_1', 'address_line_2', 'city', 'state', 'zip_code', 'country')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
