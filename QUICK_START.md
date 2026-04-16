# YouTube Clone - Quick Start Guide

## ⚡ 60-Second Setup

### 1. Start Backend
```powershell
cd C:\Users\ASHIK S\Desktop\youtube-clone\backend
python manage.py runserver
# → Running at http://localhost:8000
```

### 2. Start Frontend (New Terminal)
```powershell
cd C:\Users\ASHIK S\Desktop\youtube-clone\frontend
npm run dev
# → Running at http://localhost:3000
```

### 3. Test Login
```
URL: http://localhost:3000
Username: testuser
Password: password123
```

---

## 🔑 Test Account
```
Username: testuser
Email: test@example.com
Password: password123
Status: ✅ Pre-created and verified
```

---

## ❌ Signup Error? (400 Bad Request)

**Why?** Username or email already exists.

**Fix:** Use unique credentials
```
Username: my_unique_name_here
Email: unique_email@example.com
Password: password12345 (8+ chars)
```

---

## 📁 Project Structure
```
C:\Users\ASHIK S\Desktop\youtube-clone\
├── backend/        → Django REST API (port 8000)
├── frontend/       → Next.js app (port 3000)
├── database/       → SQL schema files
└── docs/           → Guides & documentation
```

---

## 🗄️ Database
- **Type:** SQLite (local development)
- **File:** `backend/db.sqlite3`
- **Tables:** 13 tables created and migrated
- **Status:** ✅ Ready to use

---

## 🧪 What Works Now
✅ Signup with unique email/username  
✅ Login with existing account  
✅ User profile page  
✅ Logout functionality  
✅ Dark mode toggle  
✅ Responsive design  

---

## 🔧 What's Being Built
- Video upload & streaming
- Comments system
- Like/dislike feature
- Subscriptions
- Search functionality
- Recommendations

---

## 📚 Full Documentation
- **SIGNUP_TROUBLESHOOTING.md** → Auth debugging
- **TESTING_GUIDE.md** → Complete test plan
- **SYSTEM_ARCHITECTURE.md** → Architecture & design
- **SETUP_INSTRUCTIONS.md** → Installation details

---

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| Port 8000 in use | Kill process: `netstat -ano \| findstr :8000` |
| Port 3000 in use | Kill process: `netstat -ano \| findstr :3000` |
| Module not found | Run: `pip install -r requirements.txt` |
| npm install failed | Delete node_modules & run: `npm install` |
| Database error | Run: `python manage.py migrate` |

---

## 🚀 Commands Reference

```powershell
# Backend
python manage.py runserver              # Start server
python manage.py migrate                # Apply migrations
python manage.py shell                  # Django shell
python manage.py createsuperuser        # Create admin

# Frontend
npm run dev                              # Start development
npm run build                            # Build for production
npm run lint                             # Check code quality

# Database
rm backend/db.sqlite3                   # Delete database
python manage.py makemigrations          # Create migrations
```

---

## 🎯 Next: Implement Video Upload
See TESTING_GUIDE.md → Phase 2 for implementation tasks.

---

**Status:** ✅ Ready for testing  
**Last Updated:** April 2026
