#!/usr/bin/env python3
"""
Fix image paths to use Django static template tag
"""

import os
import re

templates_dir = 'templates'

def fix_image_paths(filepath):
    """Fix image paths in a template"""
    with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()
    
    original = content
    
    # Pattern 1: src="images/something.png" -> src="{% static 'images/something.png' %}"
    # But only if not already wrapped in {% static %}
    
    # Fix: images/Favicon.png -> {% static 'images/Favicon.png' %}
    patterns = [
        (r'src="images/([^"]+)"', r'src="{% static \'images/\1\' %}"'),
        (r"src='images/([^']+)'", r"src='{% static \"images/\1\" %}'"),
        (r'href="images/([^"]+)"', r'href="{% static \'images/\1\' %}"'),
    ]
    
    for pattern, replacement in patterns:
        # Only replace if not already has {% static
        matches = re.finditer(pattern, content)
        for match in matches:
            full_match = match.group(0)
            # Check if this is not already wrapped in static
            start_pos = max(0, match.start() - 20)
            context = content[start_pos:match.end()]
            if '{% static' not in context:
                content = content.replace(full_match, re.sub(pattern, replacement, full_match))
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def main():
    print("=" * 60)
    print("Fixing Image Paths to use Django Static Tags")
    print("=" * 60)
    
    fixed_count = 0
    
    for filename in os.listdir(templates_dir):
        if filename.endswith('.html'):
            filepath = os.path.join(templates_dir, filename)
            if fix_image_paths(filepath):
                print(f"✓ Fixed image paths in: {filename}")
                fixed_count += 1
    
    print("=" * 60)
    print(f"\n✅ Fixed images in {fixed_count} templates")

if __name__ == '__main__':
    main()
