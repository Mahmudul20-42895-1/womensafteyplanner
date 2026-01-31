# Quick Start Guide

## Running the Application

### Windows:
```
python manage.py runserver
```

### Mac/Linux:
```
./run_server.sh
```
Or:
```
python manage.py runserver
```

## Access URLs

- **Main Application**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## Login Credentials

### Admin (Full Access)
- Username: `admin`
- Password: `admin123`

### Responder
- Username: `responder1`
- Password: `responder123`

### Regular User
- Username: `user1`
- Password: `user123`

## First Time Setup

If this is your first time running the project:

1. Install Python 3.8+ if not already installed
2. Open terminal/command prompt in project directory
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Run the server:
   ```
   python manage.py runserver
   ```
5. Open browser and go to http://127.0.0.1:8000/

## Resetting Sample Data

If you want to reset the sample data:

```bash
python populate_data.py
```

## Troubleshooting

**Port already in use?**
```
python manage.py runserver 8080
```
Then access at http://127.0.0.1:8080/

**Database errors?**
```
python manage.py migrate
python populate_data.py
```

## Need Help?

Check the full README.md file for detailed documentation.
