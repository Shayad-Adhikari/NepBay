from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from products.models import Category, Product, AuctionCategory, Auction
from payments.models import PaymentMethod
from accounts.models import UserProfile
from django.utils import timezone
from datetime import timedelta

class Command(BaseCommand):
    help = 'Populate initial data for NepBay'

    def handle(self, *args, **options):
        self.stdout.write('Populating initial data...')
        
        # Create test user if not exists
        test_seller, created = User.objects.get_or_create(
            username='test_seller',
            defaults={
                'email': 'seller@nepbay.com',
                'first_name': 'Test',
                'last_name': 'Seller',
            }
        )
        if created:
            test_seller.set_password('testpass123')
            test_seller.save()
            self.stdout.write('Created test seller user')
        
        # Create categories
        categories_data = [
            {'name': 'Electronics', 'description': 'Electronic devices and gadgets'},
            {'name': 'Fashion', 'description': 'Clothing, shoes, and accessories'},
            {'name': 'Home & Garden', 'description': 'Home decor and garden items'},
            {'name': 'Sports', 'description': 'Sports equipment and fitness gear'},
            {'name': 'Books', 'description': 'Books, magazines, and educational materials'},
            {'name': 'Automotive', 'description': 'Car parts and accessories'},
            {'name': 'Health & Beauty', 'description': 'Health and beauty products'},
            {'name': 'Toys & Games', 'description': 'Toys, games, and entertainment'},
        ]
        
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            if created:
                self.stdout.write(f'Created category: {category.name}')
        
        # Create auction categories
        auction_categories_data = [
            {'name': 'Antiques & Collectibles', 'description': 'Vintage items and collectibles'},
            {'name': 'Art & Crafts', 'description': 'Original artwork and handmade crafts'},
            {'name': 'Jewelry & Watches', 'description': 'Fine jewelry and luxury timepieces'},
            {'name': 'Electronics', 'description': 'Electronic devices and gadgets'},
            {'name': 'Vehicles', 'description': 'Cars, motorcycles, and other vehicles'},
            {'name': 'Real Estate', 'description': 'Properties and land'},
            {'name': 'Sports Memorabilia', 'description': 'Sports collectibles and memorabilia'},
            {'name': 'Books & Manuscripts', 'description': 'Rare books and historical documents'},
        ]
        
        for cat_data in auction_categories_data:
            category, created = AuctionCategory.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            if created:
                self.stdout.write(f'Created auction category: {category.name}')
        
        # Create payment methods
        payment_methods_data = [
            {
                'name': 'eSewa',
                'code': 'esewa',
                'description': 'Nepal\'s leading digital wallet',
                'is_active': True,
                'minimum_amount': 1.00,
                'maximum_amount': 100000.00,
                'processing_fee': 0.00,
                'processing_fee_type': 'percentage'
            },
            {
                'name': 'Khalti',
                'code': 'khalti',
                'description': 'Digital payment solution',
                'is_active': True,
                'minimum_amount': 1.00,
                'maximum_amount': 100000.00,
                'processing_fee': 0.00,
                'processing_fee_type': 'percentage'
            },
            {
                'name': 'Cash on Delivery',
                'code': 'cod',
                'description': 'Pay when you receive your order',
                'is_active': True,
                'minimum_amount': 0.00,
                'maximum_amount': 50000.00,
                'processing_fee': 0.00,
                'processing_fee_type': 'fixed'
            },
            {
                'name': 'Bank Transfer',
                'code': 'bank_transfer',
                'description': 'Direct bank transfer',
                'is_active': True,
                'minimum_amount': 100.00,
                'maximum_amount': 1000000.00,
                'processing_fee': 0.00,
                'processing_fee_type': 'fixed'
            }
        ]
        
        for pm_data in payment_methods_data:
            payment_method, created = PaymentMethod.objects.get_or_create(
                code=pm_data['code'],
                defaults=pm_data
            )
            if created:
                self.stdout.write(f'Created payment method: {payment_method.name}')
        
        # Get categories for products
        electronics_category = Category.objects.get(name='Electronics')
        fashion_category = Category.objects.get(name='Fashion')
        home_category = Category.objects.get(name='Home & Garden')
        health_category = Category.objects.get(name='Health & Beauty')
        
        # Create sample products
        products_data = [
            {
                'name': 'Traditional Nepali Kurta',
                'description': 'Handcrafted traditional Nepali kurta made from pure cotton. Features intricate embroidery and comfortable fit.',
                'short_description': 'Traditional Nepali kurta with embroidery',
                'category': fashion_category,
                'price': 2500.00,
                'original_price': 3000.00,
                'stock_quantity': 15,
                'condition': 'new',
                'brand': 'Nepali Heritage',
                'is_featured': True,
                'is_bestseller': True,
            },
            {
                'name': 'Handwoven Pashmina Shawl',
                'description': 'Luxurious handwoven pashmina shawl from the Himalayas. Made from the finest wool with traditional patterns.',
                'short_description': 'Luxurious handwoven pashmina shawl',
                'category': fashion_category,
                'price': 8500.00,
                'original_price': 10000.00,
                'stock_quantity': 8,
                'condition': 'new',
                'brand': 'Himalayan Crafts',
                'is_featured': True,
            },
            {
                'name': 'Organic Honey - Pure Himalayan',
                'description': 'Pure organic honey collected from the pristine Himalayan forests. Rich in nutrients and natural sweetness.',
                'short_description': 'Pure organic Himalayan honey',
                'category': health_category,
                'price': 1200.00,
                'original_price': 1500.00,
                'stock_quantity': 25,
                'condition': 'new',
                'brand': 'Himalayan Nature',
                'is_bestseller': True,
            },
            {
                'name': 'Wireless Bluetooth Headphones',
                'description': 'High-quality wireless Bluetooth headphones with noise cancellation and long battery life.',
                'short_description': 'Wireless Bluetooth headphones with noise cancellation',
                'category': electronics_category,
                'price': 4500.00,
                'original_price': 6000.00,
                'stock_quantity': 12,
                'condition': 'new',
                'brand': 'TechNepal',
                'is_featured': True,
            },
            {
                'name': 'Handcrafted Wooden Bowl Set',
                'description': 'Beautiful handcrafted wooden bowl set made from sustainable Nepali wood. Perfect for serving and decoration.',
                'short_description': 'Handcrafted wooden bowl set',
                'category': home_category,
                'price': 1800.00,
                'original_price': 2200.00,
                'stock_quantity': 20,
                'condition': 'new',
                'brand': 'Nepali Woodcraft',
            },
        ]
        
        for product_data in products_data:
            product, created = Product.objects.get_or_create(
                name=product_data['name'],
                seller=test_seller,
                defaults=product_data
            )
            if created:
                self.stdout.write(f'Created product: {product.name}')
        
        # Get auction categories for auctions
        antiques_category = AuctionCategory.objects.get(name='Antiques & Collectibles')
        art_category = AuctionCategory.objects.get(name='Art & Crafts')
        jewelry_category = AuctionCategory.objects.get(name='Jewelry & Watches')
        vehicles_category = AuctionCategory.objects.get(name='Vehicles')
        
        # Create sample auctions
        auctions_data = [
            {
                'title': 'Vintage Nepali Silver Coin Collection',
                'description': 'Rare collection of vintage Nepali silver coins from the 19th century. Includes coins from various reigns and historical periods.',
                'short_description': 'Rare vintage Nepali silver coin collection',
                'category': antiques_category,
                'starting_bid': 50000.00,
                'reserve_price': 75000.00,
                'buy_now_price': 150000.00,
                'min_bid_increment': 1000.00,
                'start_time': timezone.now(),
                'end_time': timezone.now() + timedelta(days=7),
                'status': 'active',
                'is_featured': True,
            },
            {
                'title': 'Original Himalayan Landscape Painting',
                'description': 'Beautiful original oil painting depicting the majestic Himalayan mountains. Painted by renowned Nepali artist.',
                'short_description': 'Original Himalayan landscape oil painting',
                'category': art_category,
                'starting_bid': 25000.00,
                'reserve_price': 35000.00,
                'buy_now_price': 80000.00,
                'min_bid_increment': 500.00,
                'start_time': timezone.now(),
                'end_time': timezone.now() + timedelta(days=5),
                'status': 'active',
                'is_featured': True,
            },
            {
                'title': 'Antique Nepali Silver Necklace',
                'description': 'Exquisite antique silver necklace with traditional Nepali design. Handcrafted in the 18th century.',
                'short_description': 'Antique Nepali silver necklace',
                'category': jewelry_category,
                'starting_bid': 15000.00,
                'reserve_price': 20000.00,
                'buy_now_price': 45000.00,
                'min_bid_increment': 500.00,
                'start_time': timezone.now(),
                'end_time': timezone.now() + timedelta(days=3),
                'status': 'active',
            },
            {
                'title': 'Classic Royal Enfield Motorcycle',
                'description': 'Well-maintained classic Royal Enfield motorcycle from 1985. Original parts and excellent condition.',
                'short_description': 'Classic Royal Enfield motorcycle 1985',
                'category': vehicles_category,
                'starting_bid': 150000.00,
                'reserve_price': 200000.00,
                'buy_now_price': 350000.00,
                'min_bid_increment': 5000.00,
                'start_time': timezone.now(),
                'end_time': timezone.now() + timedelta(days=10),
                'status': 'active',
            },
        ]
        
        for auction_data in auctions_data:
            auction, created = Auction.objects.get_or_create(
                title=auction_data['title'],
                seller=test_seller,
                defaults=auction_data
            )
            if created:
                self.stdout.write(f'Created auction: {auction.title}')
        
        self.stdout.write(self.style.SUCCESS('Successfully populated initial data!')) 