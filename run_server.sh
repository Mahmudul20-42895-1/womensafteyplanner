#!/bin/bash

echo "=========================================="
echo "Women's Safety Planner - Starting Server"
echo "=========================================="
echo ""
echo "Default Login Credentials:"
echo "--------------------------"
echo "Admin:     admin / admin123"
echo "Responder: responder1 / responder123"
echo "User:      user1 / user123"
echo ""
echo "Access the application at: http://127.0.0.1:8000/"
echo "Admin panel at: http://127.0.0.1:8000/admin/"
echo ""
echo "Press Ctrl+C to stop the server"
echo "=========================================="
echo ""

python manage.py runserver
