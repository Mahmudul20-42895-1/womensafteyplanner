# Women's Safety Planner - Django Web Application

A comprehensive women's safety planning and emergency response platform built with Django.

## Features

### User Features
- Emergency contact management
- Safety plan creation (Home, Work, Travel)
- Safe location mapping
- Safety circle management
- Emergency alert system
- Resource directory
- Personal safety dashboard

### Responder Features
- Emergency response management
- Real-time emergency notifications
- Schedule management
- Location-based emergency mapping
- Case management

### Admin Features
- User management
- Emergency oversight
- Analytics and reporting
- Content management
- System settings

## Technology Stack

- **Backend**: Django 5.2.8
- **Database**: SQLite (default, can be changed to PostgreSQL/MySQL)
- **Frontend**: HTML, CSS, JavaScript (included)
- **Authentication**: Django's built-in authentication
- **Admin Panel**: Django Admin

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Extract the Project
Unzip the project file to your desired location.

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Migrations
The database is already set up, but if you need to reset:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 4: (Optional) Create Superuser
If you want to create a new admin user:
```bash
python manage.py createsuperuser
```

### Step 5: Run the Development Server
```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## Default Login Credentials

The system comes with pre-populated sample data and users:

### Admin Access
- **Username**: admin
- **Password**: admin123
- **Access**: Full system control via Django admin panel
- **URL**: http://127.0.0.1:8000/admin/

### Responder Access
- **Username**: responder1
- **Password**: responder123
- **Access**: Emergency response and management features

### User Access
- **Username**: user1
- **Password**: user123
- **Access**: Personal safety planning and emergency features

## Project Structure

```
women_safety_project/
├── core/                          # Main application
│   ├── migrations/                # Database migrations
│   ├── admin.py                   # Django admin configuration
│   ├── models.py                  # Database models
│   ├── views.py                   # View functions
│   └── urls.py                    # URL routing
├── safety_planner/                # Project settings
│   ├── settings.py                # Django settings
│   ├── urls.py                    # Main URL configuration
│   └── wsgi.py                    # WSGI configuration
├── templates/                     # HTML templates
│   ├── index.html                 # Landing page
│   ├── login.html                 # Login page
│   ├── signup.html                # Registration page
│   ├── user-*.html                # User dashboard pages
│   ├── admin-*.html               # Admin dashboard pages
│   └── responder-*.html           # Responder dashboard pages
├── static/                        # Static files
│   └── images/                    # Images and assets
├── media/                         # User uploaded files
├── db.sqlite3                     # Database file
├── manage.py                      # Django management script
├── populate_data.py               # Sample data script
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## Database Models

### User
- Custom user model with user types (user, responder, admin)
- Profile information and authentication

### EmergencyContact
- User's emergency contacts
- Primary contact designation

### SafetyPlan
- Personal safety plans by type
- Step-by-step procedures

### SafeLocation
- Safe places with GPS coordinates
- Location categories (police, hospital, shelter, etc.)

### SafetyCircle
- Trusted contacts for location sharing
- Permission management

### Emergency
- Emergency incident tracking
- Status and priority management
- Responder assignment

### Resource
- Community resources directory
- Contact information and categorization

### ResponderSchedule
- Responder availability tracking
- Weekly schedule management

### Notification
- User notifications
- Emergency alerts

## Usage Guide

### For Users
1. Sign up or log in
2. Set up emergency contacts
3. Create safety plans
4. Add safe locations
5. Build your safety circle
6. In case of emergency, trigger alert

### For Responders
1. Log in to responder dashboard
2. View active emergencies
3. Assign yourself to emergencies
4. Update emergency status
5. Manage your schedule

### For Admins
1. Access Django admin panel
2. Manage users and permissions
3. Monitor all emergencies
4. Add/edit resources
5. View analytics

## API Endpoints

The system includes several AJAX endpoints for dynamic operations:

- `/api/emergency-contact/add/` - Add emergency contact
- `/api/safety-plan/add/` - Create safety plan
- `/api/safe-location/add/` - Add safe location
- `/api/safety-circle/add/` - Add circle member
- `/api/emergency/create/` - Create emergency alert
- `/api/notifications/` - Get notifications

## Customization

### Changing Database
Edit `safety_planner/settings.py` to use PostgreSQL or MySQL:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Adding More Features
1. Create new models in `core/models.py`
2. Add views in `core/views.py`
3. Configure URLs in `core/urls.py`
4. Create templates in `templates/`

## Security Notes

⚠️ **Important for Production:**

1. Change `SECRET_KEY` in settings.py
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS`
4. Use environment variables for sensitive data
5. Set up HTTPS
6. Use strong passwords
7. Enable Django's security middleware
8. Regular database backups

## Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8080
```

### Database Errors
```bash
# Reset database
rm db.sqlite3
python manage.py migrate
python populate_data.py
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

## Support & Contact

For issues or questions about this application, please refer to the Django documentation:
- Django Docs: https://docs.djangoproject.com/
- Django Admin: https://docs.djangoproject.com/en/stable/ref/contrib/admin/

## License

This project is for educational and safety purposes.

## Acknowledgments

Built with Django framework and designed to promote women's safety and empowerment.
