#!/usr/bin/env python3
"""
Advanced script to fix ALL remaining hardcoded links in HTML files
"""

import os
import re

templates_dir = 'templates'

# URL patterns to fix
patterns_to_fix = [
    # Pattern: href="anything.html" -> Check and convert
    (r'href="([^"]*\.html)"', 'href'),
    (r"href='([^']*\.html)'", 'href'),
]

# Comprehensive URL mapping
url_map = {
    # Root/Home
    '/': "{% url 'index' %}",
    './': "{% url 'index' %}",
    '../': "{% url 'index' %}",
    
    # Authentication
    'login.html': "{% url 'login' %}",
    'signup.html': "{% url 'signup' %}",
    'index.html': "{% url 'index' %}",
    
    # Dashboard
    'dashboard.html': "{% url 'dashboard' %}",
    'user-dashboard.html': "{% url 'user_dashboard' %}",
    'admin-dashboard.html': "{% url 'admin_dashboard' %}",
    'admin-dshboard.html': "{% url 'admin_dashboard' %}",
    'responder-dashboard.html': "{% url 'responder_dashboard' %}",
    
    # User pages
    'user-emergency-contacts.html': "{% url 'emergency_contacts' %}",
    'emergency-contacts.html': "{% url 'emergency_contacts' %}",
    'user-safety-plans.html': "{% url 'safety_plans' %}",
    'safety-plans.html': "{% url 'safety_plans' %}",
    'user-safe-locations.html': "{% url 'safe_locations' %}",
    'safe-locations.html': "{% url 'safe_locations' %}",
    'user-safety-circle.html': "{% url 'safety_circle' %}",
    'safety-circle.html': "{% url 'safety_circle' %}",
    'user-resources.html': "{% url 'resources' %}",
    'resources.html': "{% url 'resources' %}",
    'user-settings.html': "{% url 'user_settings' %}",
    'settings.html': "{% url 'user_settings' %}",
    'user-home-safety.html': "{% url 'home_safety' %}",
    'home-safety.html': "{% url 'home_safety' %}",
    'user-work-safety.html': "{% url 'work_safety' %}",
    'work-safety.html': "{% url 'work_safety' %}",
    'user-travel-safety.html': "{% url 'travel_safety' %}",
    'travel-safety.html': "{% url 'travel_safety' %}",
    
    # Admin pages
    'admin-users.html': "{% url 'admin_users' %}",
    'admin-emergencies.html': "{% url 'admin_emergencies' %}",
    'admin-analytics.html': "{% url 'admin_analytics' %}",
    'admin-content.html': "{% url 'admin_content' %}",
    'admin-settings.html': "{% url 'admin_settings' %}",
    
    # Responder pages
    'responder-emergencies.html': "{% url 'responder_emergencies' %}",
    'responder-emergencies..html': "{% url 'responder_emergencies' %}",
    'responder-map.html': "{% url 'responder_map' %}",
    'responder-schedule.html': "{% url 'responder_schedule' %}",
    'responder-management.html': "{% url 'responder_management' %}",
    'responder-resources.html': "{% url 'responder_resources' %}",
}

def fix_template(filepath):
    """Fix all links in a template file"""
    with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()
    
    original = content
    
    # Fix each mapped URL
    for old_url, new_url in url_map.items():
        # href="old_url"
        content = content.replace(f'href="{old_url}"', f'href="{new_url}"')
        # href='old_url'
        content = content.replace(f"href='{old_url}'", f"href='{new_url}'")
    
    # Write back if changed
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def add_static_load(filepath):
    """Add {% load static %} if not present"""
    with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()
    
    # Check if {% load static %} already exists
    if '{% load static %}' not in content and '{% load static' not in content:
        # Add after <!DOCTYPE html> or at the beginning
        if '<!DOCTYPE html>' in content or '<!doctype html>' in content:
            # Add right after DOCTYPE
            content = re.sub(
                r'(<!DOCTYPE html>|<!doctype html>)\s*',
                r'\1\n{% load static %}\n',
                content,
                count=1,
                flags=re.IGNORECASE
            )
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
    return False

def main():
    print("=" * 60)
    print("Advanced HTML Link Fixer for Django")
    print("=" * 60)
    
    fixed_links = 0
    fixed_static = 0
    
    for filename in os.listdir(templates_dir):
        if filename.endswith('.html'):
            filepath = os.path.join(templates_dir, filename)
            
            # Fix links
            if fix_template(filepath):
                print(f"✓ Fixed links in: {filename}")
                fixed_links += 1
            
            # Add static tag
            if add_static_load(filepath):
                print(f"  + Added static loader to: {filename}")
                fixed_static += 1
    
    print("=" * 60)
    print(f"\nResults:")
    print(f"  Templates with fixed links: {fixed_links}")
    print(f"  Templates with static loader added: {fixed_static}")
    print("\n✅ All templates updated successfully!")

if __name__ == '__main__':
    main()
