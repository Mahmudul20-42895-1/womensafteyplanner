#!/usr/bin/env python3
"""
Script to convert hardcoded HTML links to Django URL tags
"""

import os
import re

# Mapping of HTML files to Django URL names
url_mappings = {
    # Public pages
    'index.html': "{% url 'index' %}",
    'login.html': "{% url 'login' %}",
    'signup.html': "{% url 'signup' %}",
    'logout/': "{% url 'logout' %}",
    
    # Dashboard
    'dashboard.html': "{% url 'dashboard' %}",
    'user-dashboard.html': "{% url 'user_dashboard' %}",
    'admin-dshboard.html': "{% url 'admin_dashboard' %}",
    'responder-dashboard.html': "{% url 'responder_dashboard' %}",
    
    # User pages
    'user-emergency-contacts.html': "{% url 'emergency_contacts' %}",
    'user-safety-plans.html': "{% url 'safety_plans' %}",
    'user-safe-locations.html': "{% url 'safe_locations' %}",
    'user-safety-circle.html': "{% url 'safety_circle' %}",
    'user-resources.html': "{% url 'resources' %}",
    'user-settings.html': "{% url 'user_settings' %}",
    'user-home-safety.html': "{% url 'home_safety' %}",
    'user-work-safety.html': "{% url 'work_safety' %}",
    'user-travel-safety.html': "{% url 'travel_safety' %}",
    
    # Admin pages
    'admin-users.html': "{% url 'admin_users' %}",
    'admin-emergencies.html': "{% url 'admin_emergencies' %}",
    'admin-analytics.html': "{% url 'admin_analytics' %}",
    'admin-content.html': "{% url 'admin_content' %}",
    'admin-settings.html': "{% url 'admin_settings' %}",
    
    # Responder pages
    'responder-emergencies..html': "{% url 'responder_emergencies' %}",
    'responder-map.html': "{% url 'responder_map' %}",
    'responder-schedule.html': "{% url 'responder_schedule' %}",
    'responder-management.html': "{% url 'responder_management' %}",
    'responder-resources.html': "{% url 'responder_resources' %}",
}

# Additional common patterns
simple_replacements = {
    'safety-plans.html': "{% url 'safety_plans' %}",
    'emergency-contacts.html': "{% url 'emergency_contacts' %}",
    'safe-locations.html': "{% url 'safe_locations' %}",
    'safety-circle.html': "{% url 'safety_circle' %}",
}

templates_dir = 'templates'

def fix_html_file(filepath):
    """Fix a single HTML file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    changes_made = 0
    
    # Replace href="filename.html" with href="{% url 'url_name' %}"
    for html_file, django_url in url_mappings.items():
        # Match href="filename.html"
        pattern1 = f'href="{html_file}"'
        if pattern1 in content:
            content = content.replace(pattern1, f'href="{django_url}"')
            changes_made += 1
        
        # Match href='filename.html'
        pattern2 = f"href='{html_file}'"
        if pattern2 in content:
            content = content.replace(pattern2, f"href='{django_url}'")
            changes_made += 1
    
    # Replace simple patterns
    for old_link, new_link in simple_replacements.items():
        pattern = f'href="{old_link}"'
        if pattern in content:
            content = content.replace(pattern, f'href="{new_link}"')
            changes_made += 1
    
    # Only write if changes were made
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return changes_made
    
    return 0

def main():
    """Main function"""
    print("Fixing HTML files to use Django URLs...")
    print("=" * 50)
    
    total_files = 0
    total_changes = 0
    
    for filename in os.listdir(templates_dir):
        if filename.endswith('.html'):
            filepath = os.path.join(templates_dir, filename)
            changes = fix_html_file(filepath)
            if changes > 0:
                print(f"✓ {filename}: {changes} links fixed")
                total_files += 1
                total_changes += changes
    
    print("=" * 50)
    print(f"\nSummary:")
    print(f"  Files modified: {total_files}")
    print(f"  Total links fixed: {total_changes}")
    print("\nDone! Your HTML files now use Django URLs.")

if __name__ == '__main__':
    main()
