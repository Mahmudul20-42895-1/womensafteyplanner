import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'safety_planner.settings')
django.setup()

from core.models import User, EmergencyContact, SafetyPlan, SafeLocation, Resource, Emergency
from django.utils import timezone

# Create users
print("Creating users...")

# Admin user
admin_user, created = User.objects.get_or_create(
    username='admin',
    defaults={
        'email': 'admin@safety.com',
        'user_type': 'admin',
        'phone': '+880-1711-111111',
        'is_staff': True,
        'is_superuser': True
    }
)
if created:
    admin_user.set_password('admin123')
    admin_user.save()
    print("✓ Admin user created: admin / admin123")
else:
    print("✓ Admin user already exists")

# Responder user
responder_user, created = User.objects.get_or_create(
    username='responder1',
    defaults={
        'email': 'responder@safety.com',
        'user_type': 'responder',
        'phone': '+880-1722-222222',
        'first_name': 'Sarah',
        'last_name': 'Johnson'
    }
)
if created:
    responder_user.set_password('responder123')
    responder_user.save()
    print("✓ Responder user created: responder1 / responder123")
else:
    print("✓ Responder user already exists")

# Regular user
regular_user, created = User.objects.get_or_create(
    username='user1',
    defaults={
        'email': 'user@safety.com',
        'user_type': 'user',
        'phone': '+880-1733-333333',
        'first_name': 'Maria',
        'last_name': 'Garcia',
        'address': 'Dhaka, Bangladesh'
    }
)
if created:
    regular_user.set_password('user123')
    regular_user.save()
    print("✓ Regular user created: user1 / user123")
else:
    print("✓ Regular user already exists")

# Create emergency contacts for user
print("\nCreating emergency contacts...")
if not regular_user.emergency_contacts.exists():
    EmergencyContact.objects.create(
        user=regular_user,
        name='John Garcia',
        relationship='Husband',
        phone='+880-1744-444444',
        email='john@email.com',
        is_primary=True
    )
    EmergencyContact.objects.create(
        user=regular_user,
        name='Lisa Martinez',
        relationship='Sister',
        phone='+880-1755-555555',
        email='lisa@email.com'
    )
    print("✓ Emergency contacts created")
else:
    print("✓ Emergency contacts already exist")

# Create safety plans
print("\nCreating safety plans...")
if not regular_user.safety_plans.exists():
    SafetyPlan.objects.create(
        user=regular_user,
        title='Home Safety Plan',
        description='Emergency procedures for home',
        plan_type='home',
        steps='1. Lock all doors and windows\n2. Call emergency contacts\n3. Move to safe room\n4. Contact authorities if needed',
        is_active=True
    )
    SafetyPlan.objects.create(
        user=regular_user,
        title='Work Safety Plan',
        description='Safety measures at workplace',
        plan_type='work',
        steps='1. Inform security\n2. Use emergency exits\n3. Contact HR\n4. Document incidents',
        is_active=True
    )
    print("✓ Safety plans created")
else:
    print("✓ Safety plans already exist")

# Create safe locations
print("\nCreating safe locations...")
if not regular_user.safe_locations.exists():
    SafeLocation.objects.create(
        user=regular_user,
        name='Dhaka Metropolitan Police Station',
        address='Motijheel, Dhaka',
        latitude=23.7334,
        longitude=90.4182,
        phone='999',
        location_type='police'
    )
    SafeLocation.objects.create(
        user=regular_user,
        name='Dhaka Medical College Hospital',
        address='Secretariat Road, Dhaka',
        latitude=23.7268,
        longitude=90.3981,
        phone='+880-2-9663131',
        location_type='hospital'
    )
    print("✓ Safe locations created")
else:
    print("✓ Safe locations already exist")

# Create resources
print("\nCreating resources...")
if not Resource.objects.exists():
    Resource.objects.create(
        title='National Emergency Hotline',
        category='hotline',
        description='24/7 emergency assistance',
        phone='999',
        is_active=True
    )
    Resource.objects.create(
        title='Women and Children Helpline',
        category='hotline',
        description='Support for women and children in distress',
        phone='109',
        is_active=True
    )
    Resource.objects.create(
        title='Bangladesh Legal Aid Services',
        category='legal',
        description='Free legal assistance for women',
        phone='+880-2-9562106',
        email='info@blast.org.bd',
        website='http://www.blast.org.bd',
        is_active=True
    )
    Resource.objects.create(
        title='One Stop Crisis Center (OCC)',
        category='shelter',
        description='Comprehensive support for violence survivors',
        address='Dhaka Medical College Hospital',
        phone='+880-2-8626812',
        is_active=True
    )
    print("✓ Resources created")
else:
    print("✓ Resources already exist")

# Create a sample emergency
print("\nCreating sample emergency...")
if not Emergency.objects.exists():
    Emergency.objects.create(
        user=regular_user,
        emergency_type='harassment',
        description='Experiencing harassment in public place',
        latitude=23.8103,
        longitude=90.4125,
        address='Gulshan, Dhaka',
        status='active',
        priority='high'
    )
    print("✓ Sample emergency created")
else:
    print("✓ Emergencies already exist")

print("\n" + "="*50)
print("Sample data created successfully!")
print("="*50)
print("\nLogin credentials:")
print("-" * 50)
print("Admin:")
print("  Username: admin")
print("  Password: admin123")
print("\nResponder:")
print("  Username: responder1")
print("  Password: responder123")
print("\nUser:")
print("  Username: user1")
print("  Password: user123")
print("-" * 50)
