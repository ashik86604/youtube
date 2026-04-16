# YouTube Clone - Signup Troubleshooting Guide

## ✅ Current Status

✅ **Backend is WORKING**
- Django server running at http://localhost:8000
- All API endpoints responding correctly
- Signup endpoint returning 400 when validation fails (this is CORRECT behavior)
- Login endpoint working

✅ **Frontend is WORKING**  
- Next.js running at http://localhost:3000
- UI rendering properly with Tailwind CSS
- Form submission handling correctly

---

## 🔴 The "Bad Request 400" Error

This is NOT a bug - it's the API correctly rejecting invalid data!

### Reason 1: Username Already Exists
```
❌ You tried: username = "testuser"
❌ Error: This username already exists in database
❌ Status: 400 Bad Request (validation failed)
```

**Existing usernames (already taken):**
- `ashik`
- `testuser`
- `testuser2`  
- `john_doe`

### Reason 2: Email Already Exists
```
❌ You tried: email = "test@example.com"
❌ Error: This email already exists in database
❌ Status: 400 Bad Request (validation failed)
```

### Reason 3: Password Too Short
```
❌ You tried: password = "short"
❌ Error: Password must be minimum 8 characters
❌ Status: 400 Bad Request (validation failed)
```

### Reason 4: Invalid Email Format
```
❌ You tried: email = "notanemail"
❌ Error: Email must have @ symbol and valid format
❌ Status: 400 Bad Request (validation failed)
```

---

## ✅ SOLUTION: How to Successfully Sign Up

### Requirements for Successful Signup:
- ✅ **Username**: 1-150 characters, unique, letters/numbers/underscores/hyphens/dots only
- ✅ **Email**: Valid format (xxx@xxx.xxx), unique, not already used
- ✅ **Password**: Minimum 8 characters, not all numbers

### Step-by-Step Instructions:

1. **Open Frontend**
   - Go to http://localhost:3000
   - You should see the login page

2. **Click "Don't have an account? Sign up"**
   - Switch to signup form

3. **Fill in credentials** (pick unique ones):
   ```
   Username: alice_smith
   Email: alice@example.com
   Password: password12345
   ```

4. **Click "Sign Up"**
   - You should get success message
   - Form clears
   - Automatically switches to login

5. **Log In with New Account**
   ```
   Username: alice_smith
   Password: password12345
   ```

6. **Verify Success**
   - Click Profile button (top right)
   - You should see "Logout" button
   - This proves token is working!

---

## 🔧 Alternative: Test with Existing User

Don't want to create a new account? Use the test account:

```
Username: testuser
Password: password123
```

This account already exists and has a valid token.

---

## 🗑️ Reset Database (Fresh Start)

If you want to delete all users and start from scratch:

### Option A: Delete SQLite Database
```powershell
cd C:\Users\ASHIK S\Desktop\youtube-clone\backend
rm db.sqlite3
python manage.py migrate
# Database is now empty - create new users
```

### Option B: Delete Specific User from Django Shell
```powershell
cd C:\Users\ASHIK S\Desktop\youtube-clone\backend
python manage.py shell
```

Then in the shell:
```python
from django.contrib.auth.models import User

# Delete a user
User.objects.filter(username='testuser').delete()

# Or delete all users
User.objects.all().delete()

# Exit
exit()
```

---

## 📋 Validation Rules (Backend)

These are enforced at the Django backend level:

### Username Validation
```
✓ Required field
✓ 1-150 characters max
✓ Alphanumeric, @, ., +, and - only
✓ Must be unique (no duplicates)
✓ Case-sensitive (TestUser ≠ testuser)
```

### Email Validation
```
✓ Required field  
✓ Valid email format (xxx@xxx.xxx)
✓ Must be unique (no duplicates)
```

### Password Validation
```
✓ Required field
✓ Minimum 8 characters
✓ Cannot be entirely numeric
✓ Cannot be a common password
✓ Stored as hashed (bcrypt)
```

---

## 🔍 Debugging API Calls

Want to test the API directly without frontend?

### Test Signup via PowerShell:
```powershell
$body = @{
    username = "newuser123"
    email = "newuser@example.com"
    password = "password12345"
} | ConvertTo-Json

$response = Invoke-WebRequest -Uri "http://localhost:8000/api/v1/auth/signup/" `
    -Method POST `
    -Headers @{"Content-Type" = "application/json"} `
    -Body $body

$response.Content | ConvertFrom-Json
```

### Test Login via PowerShell:
```powershell
$body = @{
    username = "testuser"
    password = "password123"
} | ConvertTo-Json

$response = Invoke-WebRequest -Uri "http://localhost:8000/api/v1/auth/login/" `
    -Method POST `
    -Headers @{"Content-Type" = "application/json"} `
    -Body $body

$response.Content | ConvertFrom-Json
```

---

## ❓ FAQ

**Q: Why do I see "Bad Request 400"?**
A: The API is validating data and rejecting invalid input. This is correct behavior. Check:
- Username is unique
- Email is unique  
- Password is 8+ characters
- Email format is valid

**Q: Can I use the same email for multiple accounts?**
A: No, each email must be unique in the system.

**Q: What's the minimum password length?**
A: 8 characters minimum.

**Q: Is the password stored securely?**
A: Yes, passwords are hashed with bcrypt before storage.

**Q: How does login work?**
A: 
1. User submits username + password
2. Backend validates against hashed password
3. Returns authentication token
4. Frontend stores token in localStorage
5. All future requests include token in Authorization header

**Q: Why can't I see detailed error messages?**
A: The frontend error handler shows validation errors. Make sure you're checking the toast notification at top of screen.

---

## ✨ What's Next

Once signup/login is working:

1. **Explore Home Page** - Should show video feed (empty for now)
2. **Try Upload Page** - Upload test videos
3. **Try Search** - Search for videos
4. **Try Profile Page** - See your profile and logout
5. **Test Comments** - Add comments to videos (once videos exist)

---

## 📞 Support

If signup still fails after using unique credentials:

1. Check browser console (F12 → Console tab) for JavaScript errors
2. Check backend logs (terminal running Django)
3. Check that both backend and frontend servers are running:
   - Backend: http://localhost:8000 (should show Django)
   - Frontend: http://localhost:3000 (should show YouTube Clone)

---

**Last Updated:** April 2026
**Status:** ✅ All systems operational
