# Smart Expiry Tracker

A Django-based web application for tracking expiry dates of items using barcode scanning and OCR technology. This project helps users manage their inventory by automatically detecting expiry dates from product packaging.

## 🚧 Project Status

**This project is currently under active development.** While core functionalities are implemented and working, there are ongoing improvements and upgrades planned. Contributions and feedback are welcome!

## ✨ Features Implemented

### Core Functionality
- **Item Management**: Add, view, and track items with expiry dates
- **Category System**: Organize items into categories (Medicine, Grocery, Household, Others)
- **Expiry Monitoring**: Automatic detection of expired and near-expiry items
- **Barcode Integration**: Scan barcodes/QR codes for quick item identification
- **OCR Technology**: Extract expiry dates from product images using advanced OCR

### Technical Features
- **Webcam Integration**: Real-time barcode scanning and OCR via webcam
- **Multiple OCR Engines**: Support for both EasyOCR and Tesseract for better accuracy
- **Responsive UI**: Clean, user-friendly web interface
- **Database Integration**: SQLite database with Django ORM
- **Admin Panel**: Django admin interface for data management

### User Interface
- Home dashboard with expiry overview
- Add items manually or with barcode scanning
- Advanced item addition with OCR expiry detection
- View all items with expiry status
- Enhanced home page with statistics

## 🔄 Features in Development

- **Comprehensive Testing**: Unit tests and integration tests
- **Performance Optimizations**: Improve OCR accuracy and speed
- **Mobile App**: Native mobile application
- **API Endpoints**: REST API for external integrations
- **Notifications**: Email/SMS alerts for expiring items
- **Data Export**: Export inventory data to various formats
- **User Authentication**: Multi-user support with login system

## 🛠️ Technology Stack

- **Backend**: Django 4.2
- **Database**: SQLite (development), PostgreSQL (production ready)
- **OCR Engines**: EasyOCR, Tesseract
- **Barcode Scanning**: PyZbar, OpenCV
- **Image Processing**: Pillow, OpenCV
- **Frontend**: HTML, CSS, JavaScript (Django templates)

## 📋 Prerequisites

- Python 3.8+
- Webcam (for barcode/OCR scanning)
- Internet connection (for OCR model downloads)

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Varun4213-bibi/smart-tracker.git
   cd smart-tracker
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Open http://127.0.0.1:8000 in your browser
   - Admin panel: http://127.0.0.1:8000/admin

## 📖 Usage

### Adding Items
1. **Manual Entry**: Use the "Add Item" form to manually enter item details
2. **Barcode Scanning**: Use "Add with Barcode" to scan product barcodes
3. **Advanced OCR**: Use "Advanced Add" with webcam to automatically extract expiry dates

### Viewing Items
- Visit the "View Items" page to see all tracked items
- Items are color-coded based on expiry status:
  - 🟢 Safe (more than 7 days)
  - 🟡 Near expiry (7 days or less)
  - 🔴 Expired

### OCR Features
- Point your webcam at product expiry dates
- The system will automatically detect and extract date information
- Supports various date formats and languages

## 🤝 Contributing

This project is in active development. To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Django framework for the robust backend
- EasyOCR and Tesseract for OCR capabilities
- PyZbar for barcode scanning
- OpenCV and Pillow for image processing



---

**Note**: This application is for personal inventory management. Always verify expiry dates manually for critical items like medications.
