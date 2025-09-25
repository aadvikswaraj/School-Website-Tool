# BD Public School - Website Management System

A comprehensive Django-based web application for **B.D. Public School** (Buddha Vikash Samiti), designed to manage the school's online presence and administrative operations.

## 🏫 About B.D. Public School

B.D. Public School is affiliated to CBSE and operates under the aegis of Budha Vikash Samiti. Located in Buddha Colony, Patna - 800001, the school is headed by Principal Smt. Madhwi Kumari and guided by the Director Shri Sheo Bihari Roy.

## 📋 Project Overview

This is a full-featured school website management system that provides both public-facing website functionality and comprehensive admin panel for managing school operations.

### 🌐 Public Website Features

- **Home Page**: Dynamic home slides, school information, and facilities showcase
- **Gallery**: Photo and video galleries organized by groups
- **Notices**: Latest school announcements and notices
- **Admission Enquiry**: Online admission enquiry form
- **Contact Us**: Contact form with school information
- **Static Pages**: Custom pages (aims, facilities, etc.)
- **Fee Payment**: Direct integration with SBI Collect for online fee payment

### 🛠 Admin Panel Features

- **Dashboard**: Analytics with charts for enquiries and contact alerts
- **Admin Management**: Multi-level admin system with permissions
- **Content Management**:
  - Home slides management
  - Gallery management (photos/videos)
  - Notice management with file attachments
  - Static pages with rich content
- **Communication Management**:
  - Admission enquiries tracking
  - Contact form submissions
- **Analytics**: Page views tracking and reporting
- **School Information**: Contact details, timings, social media links

## 🔧 System Requirements

- **Python**: 3.7+ (tested with 3.8, 3.10, 3.12)
- **Database**: MySQL
- **Web Server**: Django Development Server (or production WSGI server)

## 📦 Dependencies

```txt
Django==3.2.12
mysqlclient==2.1.0
Pillow==9.0.0
django-environ==0.8.1
django-user-agents==0.4.0
```

## 🚀 Installation & Setup

### 1. Clone Repository
```powershell
git clone [repository-url]
cd bdps-project
```

### 2. Environment Configuration
Create a `.env` file in the `bdps` directory and configure database settings:
```env
DB_NAME=your_database_name
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306
```

### 3. Virtual Environment Setup
```powershell
pip install virtualenv
virtualenv env
.\env\Scripts\activate
```

### 4. Install Dependencies
```powershell
pip install -r .\requirements.txt
```

### 5. Database Setup
```powershell
python manage.py makemigrations
python manage.py migrate
```

### 6. Run Development Server
```powershell
python manage.py runserver
```

## 🌍 Access URLs

- **Public Website**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Django Admin**: http://127.0.0.1:8000/django-admin/

## 🔐 Default Admin Access

**⚠️ SECURITY WARNING**: Use only for initial setup when no admin users exist in the database.

- **Username**: `root`
- **Password**: `QjenX3482`

**Important**: Change this immediately after creating your first admin user.

## 🏗 Project Structure

```
bdps-project/
├── bdps/                    # Django project settings
├── core/                    # Main website application
├── webadmin/               # Admin panel application
├── templates/              # HTML templates
├── static/                 # Static files (CSS, JS, images)
├── media/                  # User uploaded files
├── frm_vldn/              # Form validation utilities
├── custom_filters/        # Custom template filters
├── password_hashing/      # Password utilities
├── json-utils/           # Configuration JSON files
├── env/                  # Virtual environment
└── requirements.txt      # Python dependencies
```

## 🎨 Key Features

### Content Management
- **Dynamic Home Slides**: Carousel management with images and links
- **Gallery System**: Organized photo/video galleries with groups
- **Rich Text Editor**: TinyMCE integration for content editing
- **File Management**: Automatic file cleanup and optimization

### User Management
- **Role-based Access**: Superadmin and custom permission levels
- **Session Tracking**: Device and browser information logging
- **Secure Authentication**: Encrypted password storage

### Communication
- **Contact Forms**: Automated enquiry management
- **Email Integration**: Contact information management
- **Social Media**: Facebook, YouTube, Instagram, Twitter links

### Analytics & Reporting
- **Dashboard Charts**: Visual analytics using Chart.js
- **Page View Tracking**: Comprehensive visitor analytics
- **Activity Monitoring**: Admin activity and session management

## 🛡 Security Features

- CSRF protection on all forms
- Secure file upload handling
- Session-based authentication
- Permission-based access control
- Automatic file cleanup to prevent disk space issues

## 💻 Technology Stack

- **Backend**: Django 3.2.12
- **Database**: MySQL
- **Frontend**: Bootstrap 5.1.3, jQuery
- **Charts**: Chart.js 2.9.4
- **Icons**: Font Awesome, Feather Icons
- **Image Gallery**: PhotoSwipe
- **Carousel**: Owl Carousel

## 🤝 Developer Contact

Developed by **Aadvik Swaraj**

## 📄 License

Copyright © 2022 B.D. Public School. All rights reserved.

---

*This project is specifically designed for B.D. Public School's requirements and includes custom features for CBSE-affiliated school management.*