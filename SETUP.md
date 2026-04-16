# YouTube Clone - Setup Instructions

## Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+ (or use Supabase)
- Redis
- Git

## Backend Setup (Django)

### 1. Create Virtual Environment
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Create .env File
```bash
cp .env.example .env
# Edit .env with your Supabase credentials
```

### 4. Apply Migrations
```bash
python manage.py migrate
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Run Server
```bash
python manage.py runserver
# Access at http://localhost:8000/admin
```

## Frontend Setup (Next.js)

### 1. Install Dependencies
```bash
cd frontend
npm install
```

### 2. Create .env.local
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_SUPABASE_URL=your_supabase_url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_anon_key
```

### 3. Run Development Server
```bash
npm run dev
# Access at http://localhost:3000
```

## Database Setup (Supabase)

### 1. Create Supabase Project
- Go to https://supabase.com
- Create a new project

### 2. Apply Schema
- Go to SQL Editor
- Paste contents of `database/schema.sql`
- Execute

### 3. Get Credentials
- Project Settings → API Keys
- Copy URL, Anon Key, and Service Key
- Update .env files

## Docker Setup (Optional)

### Build and Run
```bash
docker-compose up --build
```

### Services:
- Backend: http://localhost:8000
- Frontend: http://localhost:3000
- PostgreSQL: localhost:5432
- Redis: localhost:6379

## Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Deployment

### Backend (Render/Railway)
```bash
git push  # Automatically deployed
```

### Frontend (Vercel)
```bash
vercel deploy
```

## API Documentation

### Base URL
`http://localhost:8000/api/v1`

### Auth Endpoints
- POST `/auth/signup` - Register new user
- POST `/auth/login` - Login
- POST `/auth/logout` - Logout
- GET `/auth/profiles/{id}` - Get user profile

### Video Endpoints
- GET `/videos/` - List videos
- POST `/videos/upload/` - Upload video
- GET `/videos/{id}/` - Get video details
- POST `/videos/{id}/view/` - Record view
- POST `/videos/{id}/like/` - Like video
- GET `/videos/trending/` - Trending videos
- GET `/videos/search/` - Search videos

### Comment Endpoints
- GET `/comments/?video_id={id}` - Get comments
- POST `/comments/` - Create comment
- PUT `/comments/{id}/` - Update comment
- DELETE `/comments/{id}/` - Delete comment
- POST `/comments/{id}/like/` - Like comment

### Subscription Endpoints
- GET `/auth/subscriptions/my_subscriptions/` - Get subscriptions
- POST `/auth/subscriptions/subscribe/` - Subscribe
- POST `/auth/subscriptions/unsubscribe/` - Unsubscribe

### Recommendation Endpoints
- GET `/recommendations/` - Get recommendations
- GET `/recommendations/trending/` - Get trending
- GET `/recommendations/related/?video_id={id}` - Get related

### Notification Endpoints
- GET `/notifications/` - Get notifications
- GET `/notifications/unread/` - Get unread
- POST `/notifications/{id}/mark_as_read/` - Mark as read

## Features Implemented

### Phase 1-6 (MVP)
- [x] User authentication (Signup/Login)
- [x] User profiles and channels
- [x] Video upload and storage
- [x] Video streaming
- [x] Like/dislike system
- [x] Comments with nested replies
- [x] Subscribe/unsubscribe
- [x] Search functionality
- [x] Trending videos
- [x] Basic recommendations
- [x] Watch history

### Phase 7-8 (Advanced)
- [ ] Shorts feature
- [ ] Playlists
- [ ] Dark mode
- [ ] Admin dashboard

### Phase 9-12 (Production)
- [ ] Full test coverage
- [ ] Load testing
- [ ] Deployment
- [ ] Monitoring
- [ ] Caching optimization

## Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL is running
- Check credentials in .env
- Run `python manage.py migrate`

### CORS Issues
- Add frontend URL to `CORS_ALLOWED_ORIGINS` in settings.py
- Restart Django server

### Video Upload Issues
- Check Supabase Storage buckets exist
- Verify file size limits
- Check storage credentials

## Support
For issues or questions, create an issue on GitHub or contact the development team.
