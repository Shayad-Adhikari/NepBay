# NepBay - Nepal's Premier E-commerce Platform

NepBay is a scalable, responsive, and Nepal-centric e-commerce platform built with Python and Django. The platform emulates core functionalities of eBay while incorporating Nepali localization and branding.

## 🚀 Features

### Core E-commerce Features
- **Product Management**: Comprehensive product catalog with categories, images, and detailed descriptions
- **Shopping Cart**: Full cart functionality with quantity management
- **Order Management**: Complete order lifecycle from creation to delivery
- **User Authentication**: Secure user registration and login system
- **Seller Dashboard**: Dedicated seller interface for product management
- **Payment Integration**: Support for eSewa, Khalti, and Cash on Delivery
- **Search & Filtering**: Advanced product search with multiple filter options
- **Wishlist**: User wishlist functionality
- **Product Reviews**: Customer review and rating system

### Nepal-Centric Features
- **Local Payment Methods**: Integration with popular Nepali payment gateways
- **Nepali Currency**: All prices in Nepali Rupees (NPR)
- **Local Categories**: Product categories relevant to Nepali market
- **Nepali Timezone**: Asia/Kathmandu timezone support
- **Local Branding**: Nepal-themed design and branding

### Technical Features
- **Responsive Design**: Mobile-first responsive design using Bootstrap 5
- **Scalable Architecture**: Modular Django app structure
- **Admin Interface**: Comprehensive Django admin for content management
- **Image Handling**: Product image upload and management
- **Security**: CSRF protection, user authentication, and secure forms

## 🛠️ Tech Stack

### Backend
- **Python 3.x**: Core programming language
- **Django 4.x**: Web framework
- **SQLite**: Development database
- **PostgreSQL**: Production database (recommended)

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Styling with custom CSS variables
- **Bootstrap 5**: Responsive framework
- **JavaScript**: Vanilla JS for interactivity
- **Font Awesome**: Icon library

### Additional Libraries
- **Pillow**: Image processing
- **django-crispy-forms**: Form styling
- **crispy-bootstrap5**: Bootstrap 5 integration

## 🎨 Design & Branding

### Color Scheme
- **Primary Navy Blue**: `#1b2a49`
- **Accent Red**: `#DC143C`
- **White Background**: `#FFFFFF`
- **Light Gray**: `#f8f9fa`
- **Dark Gray**: `#343a40`

### Typography
- **Font Family**: Roboto (Google Fonts)
- **Font Weights**: 300, 400, 500, 700

### Logo
- **Location**: `/static/logo/logo.svg`
- **Format**: SVG for scalability

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Git

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd nepbay
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv nepbay_env
   source nepbay_env/bin/activate  # On Windows: nepbay_env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Populate initial data**
   ```bash
   python manage.py populate_data
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Main site: http://localhost:8000
   - Admin panel: http://localhost:8000/admin

## 🏗️ Project Structure

```
nepbay/
├── accounts/          # User authentication and profiles
├── products/          # Product catalog and management
├── orders/           # Shopping cart and order management
├── payments/         # Payment processing
├── nepbay/           # Main project settings
├── templates/        # HTML templates
├── static/           # Static files (CSS, JS, images)
├── media/            # User-uploaded files
├── manage.py         # Django management script
└── requirements.txt  # Python dependencies
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

### Database Configuration
For production, update `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'nepbay_db',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 🚀 Deployment

### Production Checklist
1. Set `DEBUG = False` in settings
2. Configure production database (PostgreSQL recommended)
3. Set up static file serving
4. Configure media file storage
5. Set up SSL certificate
6. Configure payment gateway credentials
7. Set up email backend for notifications

### Recommended Hosting
- **Heroku**: Easy deployment with PostgreSQL
- **DigitalOcean**: VPS with full control
- **AWS**: Scalable cloud infrastructure

## 📱 Features Overview

### For Customers
- Browse products by category
- Search and filter products
- Add items to cart and wishlist
- Complete checkout process
- Track order status
- Leave product reviews
- Manage profile and addresses

### For Sellers
- Register as a seller
- Add and manage products
- Track sales and orders
- Manage inventory
- View customer reviews

### For Administrators
- Manage users and sellers
- Monitor orders and payments
- Manage product categories
- Configure payment methods
- View analytics and reports

## 🔒 Security Features

- CSRF protection on all forms
- User authentication and authorization
- Secure password handling
- Input validation and sanitization
- SQL injection prevention
- XSS protection

## 🧪 Testing

Run tests with:
```bash
python manage.py test
```

## 📈 Future Enhancements

### Planned Features
- **Real-time Chat**: Customer-seller communication
- **Advanced Analytics**: Sales and user behavior tracking
- **Mobile App**: Native iOS and Android apps
- **AI Recommendations**: Product recommendation engine
- **Multi-language Support**: Nepali and English
- **Advanced Search**: Elasticsearch integration
- **Inventory Management**: Advanced stock management
- **Loyalty Program**: Customer rewards system

### Payment Gateway Integration
- **eSewa**: Full integration with eSewa API
- **Khalti**: Complete Khalti payment integration
- **Bank Transfer**: Direct bank transfer processing
- **International Payments**: PayPal and Stripe integration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new features
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Team

- **Developer**: [Your Name]
- **Design**: [Designer Name]
- **Testing**: [Tester Name]

## 📞 Support

For support and questions:
- Email: support@nepbay.com
- Phone: +977-1-4XXXXXX
- Address: Kathmandu, Nepal

## 🙏 Acknowledgments

- Django community for the excellent framework
- Bootstrap team for the responsive framework
- Font Awesome for the icon library
- All contributors and testers

---

**NepBay** - Connecting Nepal through e-commerce! 🇳🇵 