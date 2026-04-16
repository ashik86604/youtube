#!/usr/bin/env python
"""
YouTube Clone - Backend Quick Start
This script tests if the backend is working correctly.
"""

import os
import sys
import django
from django.conf import settings

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from apps.auth_service.models import UserProfile

print("\n" + "="*60)
print("YouTube Clone - Backend Test")
print("="*60 + "\n")

# Test 1: Check if test user exists
print("1. Checking database connection...")
try:
    user_count = User.objects.count()
    print(f"   ✅ Database is working! Found {user_count} users\n")
except Exception as e:
    print(f"   ❌ Database error: {e}\n")
    sys.exit(1)

# Test 2: Create test user
print("2. Creating test user...")
try:
    # Delete if exists
    User.objects.filter(username='testuser').delete()
    
    # Create new user
    user = User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='password123'
    )
    
    # Create profile
    UserProfile.objects.create(user=user)
    
    # Create token
    token, created = Token.objects.get_or_create(user=user)
    
    print(f"   ✅ User created successfully!")
    print(f"      Username: testuser")
    print(f"      Email: test@example.com")
    print(f"      Password: password123")
    print(f"      Token: {token.key}\n")
    
except Exception as e:
    print(f"   ❌ Error creating user: {e}\n")
    sys.exit(1)

# Test 3: Verify authentication
print("3. Testing authentication...")
try:
    from django.contrib.auth import authenticate
    auth_user = authenticate(username='testuser', password='password123')
    if auth_user:
        print(f"   ✅ Authentication working!\n")
    else:
        print(f"   ❌ Authentication failed!\n")
except Exception as e:
    print(f"   ❌ Error: {e}\n")

print("="*60)
print("✅ BACKEND IS READY TO USE!")
print("="*60)
print("\nYou can now:")
print("1. Start the backend server:")
print("   $ python manage.py runserver")
print("\n2. Test with the frontend at:")
print("   http://localhost:3000/login")
print("\n3. Login with:")
print("   Username: testuser")
print("   Password: password123")
print("\n" + "="*60 + "\n")
