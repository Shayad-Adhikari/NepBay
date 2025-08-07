from django import forms
from django.contrib.auth.models import User
from .models import Product, ProductImage, ProductReview, Auction, AuctionImage, Bid, AuctionCategory
from django.utils import timezone
from datetime import timedelta

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['category', 'name', 'description', 'short_description', 'price', 'original_price', 
                 'stock_quantity', 'condition', 'brand', 'model', 'weight', 'dimensions', 
                 'is_active', 'is_featured', 'is_bestseller']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'short_description': forms.Textarea(attrs={'rows': 3}),
        }

    def clean(self):
        cleaned_data = super().clean()
        price = cleaned_data.get('price')
        original_price = cleaned_data.get('original_price')
        
        if original_price and price and original_price <= price:
            raise forms.ValidationError("Original price must be greater than current price for discount.")
        
        return cleaned_data

class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage
        fields = ['image', 'alt_text', 'is_primary', 'order']

class ReviewForm(forms.ModelForm):
    class Meta:
        model = ProductReview
        fields = ['rating', 'title', 'comment']
        widgets = {
            'comment': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['rating'].widget = forms.Select(choices=[
            (1, '1 Star - Poor'),
            (2, '2 Stars - Fair'),
            (3, '3 Stars - Good'),
            (4, '4 Stars - Very Good'),
            (5, '5 Stars - Excellent'),
        ])

class ProductSearchForm(forms.Form):
    query = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Search products...'}))
    category = forms.ModelChoiceField(queryset=None, required=False, empty_label="All Categories")
    min_price = forms.DecimalField(required=False, min_value=0, widget=forms.NumberInput(attrs={'placeholder': 'Min Price'}))
    max_price = forms.DecimalField(required=False, min_value=0, widget=forms.NumberInput(attrs={'placeholder': 'Max Price'}))
    condition = forms.ChoiceField(choices=[('', 'All Conditions')] + Product.CONDITION_CHOICES, required=False)
    sort_by = forms.ChoiceField(choices=[
        ('', 'Sort by'),
        ('name', 'Name A-Z'),
        ('-name', 'Name Z-A'),
        ('price', 'Price Low to High'),
        ('-price', 'Price High to Low'),
        ('-created_at', 'Newest First'),
        ('created_at', 'Oldest First'),
    ], required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from .models import Category
        self.fields['category'].queryset = Category.objects.filter(is_active=True)

class AuctionForm(forms.ModelForm):
    class Meta:
        model = Auction
        fields = ['category', 'title', 'description', 'short_description', 'starting_bid', 
                 'reserve_price', 'buy_now_price', 'min_bid_increment', 'start_time', 'end_time']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'short_description': forms.Textarea(attrs={'rows': 3}),
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set default start time to now
        if not self.instance.pk:
            self.fields['start_time'].initial = timezone.now()
            self.fields['end_time'].initial = timezone.now() + timedelta(days=7)

    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        starting_bid = cleaned_data.get('starting_bid')
        reserve_price = cleaned_data.get('reserve_price')
        buy_now_price = cleaned_data.get('buy_now_price')

        if start_time and end_time and start_time >= end_time:
            raise forms.ValidationError("End time must be after start time.")

        if start_time and start_time < timezone.now():
            raise forms.ValidationError("Start time cannot be in the past.")

        if starting_bid and starting_bid <= 0:
            raise forms.ValidationError("Starting bid must be greater than 0.")

        if reserve_price and starting_bid and reserve_price <= starting_bid:
            raise forms.ValidationError("Reserve price must be greater than starting bid.")

        if buy_now_price and starting_bid and buy_now_price <= starting_bid:
            raise forms.ValidationError("Buy now price must be greater than starting bid.")

        return cleaned_data

class AuctionImageForm(forms.ModelForm):
    class Meta:
        model = AuctionImage
        fields = ['image', 'alt_text', 'is_primary', 'order']

class BidForm(forms.ModelForm):
    class Meta:
        model = Bid
        fields = ['amount']
        widgets = {
            'amount': forms.NumberInput(attrs={'step': '0.01', 'min': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        self.auction = kwargs.pop('auction', None)
        super().__init__(*args, **kwargs)
        if self.auction:
            min_bid = self.auction.get_minimum_bid()
            self.fields['amount'].widget.attrs['min'] = str(min_bid)
            self.fields['amount'].help_text = f"Minimum bid: NPR {min_bid}"

    def clean_amount(self):
        amount = self.cleaned_data['amount']
        if self.auction:
            min_bid = self.auction.get_minimum_bid()
            if amount < min_bid:
                raise forms.ValidationError(f"Bid must be at least NPR {min_bid}")
        return amount

class AutoBidForm(forms.ModelForm):
    class Meta:
        model = Bid
        fields = ['max_auto_bid']
        widgets = {
            'max_auto_bid': forms.NumberInput(attrs={'step': '0.01', 'min': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        self.auction = kwargs.pop('auction', None)
        super().__init__(*args, **kwargs)
        if self.auction:
            min_bid = self.auction.get_minimum_bid()
            self.fields['max_auto_bid'].widget.attrs['min'] = str(min_bid)
            self.fields['max_auto_bid'].help_text = f"Maximum auto-bid amount (minimum: NPR {min_bid})"

    def clean_max_auto_bid(self):
        max_auto_bid = self.cleaned_data['max_auto_bid']
        if self.auction:
            min_bid = self.auction.get_minimum_bid()
            if max_auto_bid < min_bid:
                raise forms.ValidationError(f"Maximum auto-bid must be at least NPR {min_bid}")
        return max_auto_bid

class AuctionSearchForm(forms.Form):
    query = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Search auctions...'}))
    category = forms.ModelChoiceField(queryset=None, required=False, empty_label="All Categories")
    status = forms.ChoiceField(choices=[
        ('', 'All Status'),
        ('active', 'Active'),
        ('ended', 'Ended'),
        ('upcoming', 'Upcoming'),
    ], required=False)
    min_bid = forms.DecimalField(required=False, min_value=0, widget=forms.NumberInput(attrs={'placeholder': 'Min Bid'}))
    max_bid = forms.DecimalField(required=False, min_value=0, widget=forms.NumberInput(attrs={'placeholder': 'Max Bid'}))
    sort_by = forms.ChoiceField(choices=[
        ('', 'Sort by'),
        ('title', 'Title A-Z'),
        ('-title', 'Title Z-A'),
        ('starting_bid', 'Starting Bid Low to High'),
        ('-starting_bid', 'Starting Bid High to Low'),
        ('current_bid', 'Current Bid Low to High'),
        ('-current_bid', 'Current Bid High to Low'),
        ('end_time', 'Ending Soon'),
        ('-end_time', 'Ending Later'),
        ('-created_at', 'Newest First'),
        ('created_at', 'Oldest First'),
    ], required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from .models import AuctionCategory
        self.fields['category'].queryset = AuctionCategory.objects.filter(is_active=True) 