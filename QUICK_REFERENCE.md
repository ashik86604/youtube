# YouTube Clone - Quick Reference Guide

## 🚀 Getting Started (5 Minutes)

### Prerequisites
```bash
# Check installations
python --version      # Should be 3.11+
node --version       # Should be 18+
npm --version        # Should be 8+
```

### 1. Setup Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # Configure with Supabase credentials
python manage.py migrate
python manage.py runserver
```

### 2. Setup Frontend
```bash
cd frontend
npm install
cp .env.example .env.local  # Configure API URL
npm run dev
```

### 3. Quick Test
```bash
# Backend API
curl http://localhost:8000/api/v1/videos/

# Frontend
open http://localhost:3000
```

---

## 📝 Key API Endpoints

### Authentication
```
POST   /auth/signup/           # Register user
POST   /auth/login/            # Login user
GET    /auth/profiles/me/      # Get current profile
PUT    /auth/profiles/update_profile/  # Update profile
```

### Videos
```
GET    /videos/                # List videos
POST   /videos/upload/         # Upload video
GET    /videos/{id}/           # Get video details
GET    /videos/{id}/view/      # Record view
POST   /videos/{id}/like/      # Like video
GET    /videos/trending/       # Trending videos
GET    /videos/search/         # Search videos
```

### Comments
```
GET    /comments/comments/     # Get comments
POST   /comments/comments/     # Create comment
PUT    /comments/{id}/         # Edit comment
DELETE /comments/{id}/         # Delete comment
```

### Channels & Subscriptions
```
POST   /auth/channels/create_channel/     # Create channel
GET    /auth/channels/my_channel/         # Get my channel
POST   /auth/subscriptions/subscribe/     # Subscribe
POST   /auth/subscriptions/unsubscribe/   # Unsubscribe
```

### Recommendations
```
GET    /recommendations/       # Get recommendations
GET    /recommendations/trending/   # Trending
GET    /recommendations/related/    # Related videos
```

### Notifications
```
GET    /notifications/         # Get notifications
GET    /notifications/unread/  # Unread only
POST   /notifications/{id}/mark_as_read/  # Mark as read
```

---

## 🔧 Configuration Files

### Backend (.env)
```env
DEBUG=False
DJANGO_SECRET_KEY=your-secret-key
DATABASE_URL=postgresql://user:pass@host:port/db
SUPABASE_URL=https://xxx.supabase.co
SUPABASE_ANON_KEY=xxx
SUPABASE_SERVICE_KEY=xxx
REDIS_URL=redis://localhost:6379/0
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_SUPABASE_URL=https://xxx.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=xxx
```

---

## 📂 Project Structure Reference

```
Backend:
- models.py      → Database models & relationships
- serializers.py → Data validation & serialization
- views.py       → API endpoints & business logic
- urls.py        → Route configuration
- admin.py       → Django admin interface

Frontend:
- page.tsx       → Next.js pages
- components/    → Reusable React components
- services/api.ts   → API client
- hooks/useAPI.ts   → React Query hooks
- context/store.ts  → Zustand state management
- types/index.ts    → TypeScript definitions
```

---

## 🧪 Testing

### Run Backend Tests
```bash
cd backend
pytest                   # Run all tests
pytest -v              # Verbose output
pytest tests/          # Specific folder
pytest -k test_name    # Specific test
```

### Run Frontend Tests
```bash
cd frontend
npm test               # Run all tests
npm run test:watch    # Watch mode
```

---

## 🐳 Docker Commands

```bash
# Build and start all services
docker-compose up --build

# Start in background
docker-compose up -d

# View logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Stop all services
docker-compose down

# Access database
docker-compose exec db psql -U postgres -d youtube_clone
```

---

## 🚀 Deployment Checklist

### Pre-Deployment
- [ ] Set `DEBUG=False` in settings
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set strong `DJANGO_SECRET_KEY`
- [ ] Configure `CORS_ALLOWED_ORIGINS`
- [ ] Set up database backups
- [ ] Configure static files CDN
- [ ] Set up SSL/HTTPS

### Backend Deployment
```bash
# Render / Railway
# 1. Connect GitHub repo
# 2. Set environment variables
# 3. Set build command: pip install -r requirements.txt && python manage.py migrate
# 4. Deploy
```

### Frontend Deployment
```bash
# Vercel
# 1. Import project
# 2. Set environment variables
# 3. Deploy (automatic on git push)
```

### Database Deployment
```sql
-- Supabase
-- 1. Create project
-- 2. Apply schema from database/schema.sql
-- 3. Configure Auth
-- 4. Setup Storage buckets
```

---

## 🔐 Security Checklist

- [x] JWT authentication implemented
- [x] CORS configured
- [x] CSRF protection enabled
- [x] Password hashing (bcrypt)
- [x] Rate limiting configured
- [x] SQL injection prevention (ORM)
- [ ] SSL/HTTPS (production only)
- [ ] Environment variables protected
- [ ] Secrets not committed
- [ ] Regular security updates

---

## 📊 Database Models

### Core Relationships
```
User (Django Auth)
  └─ UserProfile
      ├─ Channel
      │   ├─ Video
      │   │   ├─ Comment
      │   │   ├─ Like
      │   │   ├─ WatchHistory
      │   │   └─ Shorts
      │   └─ Subscription
      └─ Notification
```

### Key Tables
- `auth_service_userprofile` - User profiles
- `auth_service_channel` - Creator channels
- `video_service_video` - Videos
- `comment_service_comment` - Comments
- `notification_service_notification` - Notifications

---

## 🐛 Common Issues & Solutions

### Issue: CORS Error
```
Solution:
1. Add frontend URL to CORS_ALLOWED_ORIGINS
2. Restart Django server
3. Clear browser cache
```

### Issue: Database Connection Failed
```
Solution:
1. Check PostgreSQL is running
2. Verify DATABASE_URL in .env
3. Run: python manage.py migrate
```

### Issue: Video Upload Fails
```
Solution:
1. Check Supabase Storage buckets exist
2. Verify storage credentials
3. Check file size limits
4. Review storage permissions
```

### Issue: JWT Token Invalid
```
Solution:
1. Verify token format: "Bearer <token>"
2. Check token expiration
3. Ensure SUPABASE_JWT_SECRET matches
4. Re-login to get new token
```

---

## 📚 Documentation Links

- **Setup Guide**: SETUP.md
- **API Documentation**: docs/API.md
- **Project Structure**: PROJECT_STRUCTURE.md
- **Delivery Summary**: PROJECT_DELIVERY.md
- **Main README**: README.md

---

## 🎯 Development Workflow

### 1. Create Feature Branch
```bash
git checkout -b feature/my-feature
```

### 2. Backend Development
```bash
cd backend
python manage.py runserver
# Create models → Migrate → Create endpoints → Test
```

### 3. Frontend Development
```bash
cd frontend
npm run dev
# Create components → Connect APIs → Test
```

### 4. Testing
```bash
# Backend
cd backend && pytest

# Frontend
cd frontend && npm test
```

### 5. Commit & Push
```bash
git add .
git commit -m "feat: add my feature"
git push origin feature/my-feature
```

### 6. Create Pull Request
- Wait for CI/CD checks
- Code review
- Merge to main

---

## 🔄 API Response Format

### Success Response (200)
```json
{
  "id": "uuid",
  "title": "Example",
  "created_at": "2024-01-01T00:00:00Z",
  ...
}
```

### List Response (200)
```json
{
  "count": 100,
  "next": "url?page=2",
  "previous": null,
  "results": [...]
}
```

### Error Response
```json
{
  "error": "Error message",
  "details": {
    "field": ["error details"]
  }
}
```

### Status Codes
```
200 OK           - Request succeeded
201 Created      - Resource created
204 No Content   - Delete successful
400 Bad Request  - Invalid data
401 Unauthorized - Auth required
403 Forbidden    - No permission
404 Not Found    - Resource not found
500 Server Error - Server error
```

---

## 🔑 Important Commands Reference

### Django
```bash
python manage.py runserver          # Start dev server
python manage.py migrate            # Apply migrations
python manage.py makemigrations     # Create migrations
python manage.py createsuperuser    # Create admin user
python manage.py shell              # Interactive shell
```

### Next.js
```bash
npm run dev                         # Start dev server
npm run build                       # Build for production
npm run start                       # Start production
npm run lint                        # Run linter
```

### Git
```bash
git clone <url>                     # Clone repo
git checkout -b <branch>            # Create branch
git add .                           # Stage changes
git commit -m "<message>"           # Commit
git push origin <branch>            # Push
```

### Docker
```bash
docker-compose up                   # Start services
docker-compose down                 # Stop services
docker-compose logs -f              # View logs
```

---

## ✅ Verification Checklist

After setup, verify:

- [ ] Backend running on http://localhost:8000
- [ ] Frontend running on http://localhost:3000
- [ ] Can access Django admin at /admin
- [ ] API endpoints respond correctly
- [ ] Database connected and migrated
- [ ] CORS working (no cross-origin errors)
- [ ] Authentication flow working
- [ ] Can upload files
- [ ] WebSocket/notifications ready (future)

---

## 📞 Quick Help

**Need Help?**
1. Check SETUP.md for step-by-step instructions
2. Review docs/API.md for endpoint details
3. Check Django/Next.js logs
4. Verify .env configuration
5. Review error messages carefully

**Common Port Conflicts?**
```bash
# Backend port 8000
lsof -i :8000           # Check what's using port
kill -9 <PID>           # Kill process

# Frontend port 3000
lsof -i :3000
kill -9 <PID>
```

---

## 🎓 Learning Resources

**Django**
- Official docs: https://www.djangoproject.com/
- DRF docs: https://www.django-rest-framework.org/

**Next.js**
- Official docs: https://nextjs.org/
- React docs: https://react.dev/

**PostgreSQL**
- Official docs: https://www.postgresql.org/docs/
- Supabase docs: https://supabase.com/docs

**Deployment**
- Render docs: https://render.com/docs
- Vercel docs: https://vercel.com/docs

---

**Last Updated**: January 2024
**Status**: ✅ Production Ready
**Next Phase**: Video Playback Implementation

**Happy Coding!** 🚀
