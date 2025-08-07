from django.contrib import admin
from .models import Payment, PaymentMethod

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['payment_id', 'order', 'user', 'amount', 'payment_method', 'status', 'created_at']
    list_filter = ['status', 'payment_method', 'currency', 'created_at']
    search_fields = ['payment_id', 'order__order_number', 'user__username', 'transaction_id']
    readonly_fields = ['payment_id', 'created_at', 'updated_at', 'paid_at', 'refunded_at']
    
    fieldsets = (
        ('Payment Information', {
            'fields': ('payment_id', 'order', 'user', 'amount', 'currency', 'payment_method', 'status')
        }),
        ('Transaction Details', {
            'fields': ('transaction_id', 'gateway_response', 'gateway_name')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'paid_at', 'refunded_at')
        }),
        ('Refund Information', {
            'fields': ('refund_amount', 'refund_reason'),
            'classes': ('collapse',)
        }),
        ('Failure Information', {
            'fields': ('failure_reason',),
            'classes': ('collapse',)
        }),
    )

@admin.register(PaymentMethod)
class PaymentMethodAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'is_active', 'minimum_amount', 'maximum_amount', 'processing_fee', 'processing_fee_type']
    list_filter = ['is_active', 'processing_fee_type', 'created_at']
    search_fields = ['name', 'code', 'description']
    list_editable = ['is_active', 'processing_fee']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'code', 'description', 'is_active', 'icon')
        }),
        ('Amount Limits', {
            'fields': ('minimum_amount', 'maximum_amount')
        }),
        ('Processing Fees', {
            'fields': ('processing_fee', 'processing_fee_type')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
