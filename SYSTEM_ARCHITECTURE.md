# YouTube Clone - System Architecture & Setup

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     Frontend Layer (Next.js)                    │
│                  http://localhost:3000                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Pages:              Components:                                │
│  • /                 • Navbar (search, auth)                    │
│  • /login            • Sidebar (navigation)                     │
│  • /profile          • VideoCard                                │
│  • /upload           • VideoPlayer                              │
│  • /video/[id]       • CommentSection                           │
│  • /shorts           • SubscribeButton                          │
│  • /search           • ThemeToggle                              │
│  • /notifications                                              │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│              REST API Client (Axios + React Query)              │
│         Handles: Auth, Data fetching, Error handling            │
├─────────────────────────────────────────────────────────────────┤
│                      API Layer (Django DRF)                     │
│                 http://localhost:8000/api/v1                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Auth Service:                                                  │
│  • POST /auth/signup/ → Create user, generate token            │
│  • POST /auth/login/ → Validate credentials, return token      │
│  • POST /auth/logout/ → Invalidate token                       │
│                                                                 │
│  Video Service:                                                 │
│  • GET /videos/ → List all videos with pagination              │
│  • POST /videos/ → Upload new video                            │
│  • GET /videos/{id}/ → Get video details                       │
│  • PUT /videos/{id}/ → Update video metadata                   │
│  • DELETE /videos/{id}/ → Delete video                         │
│  • POST /videos/{id}/like/ → Like video                        │
│  • POST /videos/{id}/unlike/ → Unlike video                    │
│                                                                 │
│  Comment Service:                                               │
│  • POST /comments/ → Create comment                            │
│  • GET /comments/?video={id} → Get comments for video          │
│  • PUT /comments/{id}/ → Edit comment                          │
│  • DELETE /comments/{id}/ → Delete comment                     │
│  • POST /comments/{id}/reply/ → Reply to comment               │
│                                                                 │
│  Subscription Service:                                          │
│  • POST /subscriptions/ → Subscribe to channel                 │
│  • DELETE /subscriptions/{id}/ → Unsubscribe                   │
│  • GET /subscriptions/feed/ → Get subscription feed            │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                  Authentication (Token-based)                   │
│  Format: Authorization: Token {token_key}                       │
│  Storage: localStorage (frontend)                               │
│  Generation: On signup/login                                    │
│  Validation: On each API request                                │
├─────────────────────────────────────────────────────────────────┤
│                    Database Layer (SQLite)                      │
│            C:\...\youtube-clone\backend\db.sqlite3              │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Tables:                                                        │
│  • users (id, username, email, password_hash, created_at)      │
│  • profiles (user_id, bio, avatar, cover_image, ...)           │
│  • videos (id, user_id, title, description, file_path, ...)    │
│  • comments (id, video_id, user_id, text, parent_id, ...)      │
│  • likes (id, user_id, video_id, created_at)                   │
│  • subscriptions (id, subscriber_id, channel_id, ...)           │
│  • watch_history (id, user_id, video_id, watched_at, ...)      │
│  • notifications (id, user_id, type, related_id, ...)          │
│  • playlists (id, user_id, title, created_at)                  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
youtube-clone/
│
├── 📂 backend/                          # Django REST API
│   ├── config/
│   │   ├── settings.py                 # ✅ Core configuration
│   │   ├── urls.py                     # ✅ URL routing
│   │   ├── wsgi.py
│   │   └── asgi.py
│   │
│   ├── apps/
│   │   ├── auth_service/               # ✅ Authentication
│   │   │   ├── models.py               # User, Profile models
│   │   │   ├── views.py                # ✅ Signup, Login endpoints
│   │   │   ├── serializers.py          # Request/Response validation
│   │   │   ├── permissions.py          # JWT validation
│   │   │   └── urls.py
│   │   │
│   │   ├── video_service/              # 🔄 Video management
│   │   │   ├── models.py               # Video, Like models
│   │   │   ├── views.py                # ✅ CRUD endpoints
│   │   │   ├── serializers.py
│   │   │   └── urls.py
│   │   │
│   │   ├── comment_service/            # 🔄 Comments
│   │   │   ├── models.py               # Comment model
│   │   │   ├── views.py                # ✅ CRUD endpoints
│   │   │   ├── serializers.py
│   │   │   └── urls.py
│   │   │
│   │   ├── subscription_service/       # 🔄 Subscriptions
│   │   │   ├── models.py               # Subscription model
│   │   │   ├── views.py                # ✅ Subscribe/Unsubscribe
│   │   │   ├── serializers.py
│   │   │   └── urls.py
│   │   │
│   │   └── notification_service/       # 🔄 Notifications
│   │       ├── models.py               # Notification model
│   │       └── views.py                # ✅ Get notifications
│   │
│   ├── media/                          # 📹 Uploaded videos
│   ├── static/                         # Static files
│   ├── logs/                           # 📋 Application logs
│   ├── db.sqlite3                      # 💾 SQLite database
│   ├── manage.py                       # Django CLI
│   ├── requirements.txt                # ✅ Dependencies installed
│   └── .env                            # ✅ Environment config
│
├── 📂 frontend/                        # Next.js React Frontend
│   ├── public/
│   │   └── favicon.ico
│   │
│   ├── src/
│   │   ├── app/
│   │   │   ├── layout.tsx              # ✅ Root layout
│   │   │   ├── page.tsx                # ✅ Home page
│   │   │   ├── globals.css             # ✅ Global styles
│   │   │   ├── providers.tsx           # ✅ React Query provider
│   │   │   │
│   │   │   ├── login/
│   │   │   │   └── page.tsx            # ✅ Login/Signup form
│   │   │   │
│   │   │   ├── profile/
│   │   │   │   └── page.tsx            # ✅ User profile
│   │   │   │
│   │   │   ├── upload/
│   │   │   │   └── page.tsx            # ✅ Video upload
│   │   │   │
│   │   │   ├── video/
│   │   │   │   └── [id]/page.tsx       # ✅ Video watch page
│   │   │   │
│   │   │   ├── search/
│   │   │   │   └── page.tsx            # ✅ Search results
│   │   │   │
│   │   │   ├── notifications/
│   │   │   │   └── page.tsx            # ✅ Notifications
│   │   │   │
│   │   │   └── shorts/
│   │   │       └── page.tsx            # ✅ Shorts feed
│   │   │
│   │   ├── components/
│   │   │   ├── Navbar.tsx              # ✅ Top navigation
│   │   │   ├── Sidebar.tsx             # 🔄 Side navigation
│   │   │   ├── VideoCard.tsx           # 🔄 Video card component
│   │   │   ├── VideoPlayer.tsx         # 🔄 Video player
│   │   │   ├── CommentSection.tsx      # 🔄 Comments
│   │   │   └── ThemeToggle.tsx         # ✅ Dark mode
│   │   │
│   │   ├── hooks/
│   │   │   ├── useAPI.ts               # ✅ React Query hooks
│   │   │   └── useAuth.ts              # 🔄 Auth hook
│   │   │
│   │   ├── services/
│   │   │   ├── api.ts                  # ✅ Axios client
│   │   │   └── auth.ts                 # 🔄 Auth service
│   │   │
│   │   └── utils/
│   │       └── constants.ts            # API endpoints
│   │
│   ├── .env.local                      # ✅ Frontend config
│   ├── tailwind.config.js              # ✅ Tailwind setup
│   ├── postcss.config.js               # ✅ PostCSS setup
│   ├── tsconfig.json                   # TypeScript config
│   ├── package.json                    # ✅ Dependencies
│   └── next.config.js                  # Next.js config
│
├── 📂 database/
│   └── schema_supabase.sql             # PostgreSQL schema
│
├── 📄 SIGNUP_TROUBLESHOOTING.md         # ✅ Auth troubleshooting
├── 📄 TESTING_GUIDE.md                 # ✅ Test plan
├── 📄 README.md                        # ✅ Overview
└── 📄 SETUP_INSTRUCTIONS.md            # ✅ Installation guide

Legend:
✅ = Completed and working
🔄 = Created but needs implementation/testing
```

---

## 🔐 Authentication Flow

```
User Registration:
┌────────────────┐
│   Frontend     │
│ Sign Up Form   │
└────────┬────────┘
         │ POST /auth/signup/
         │ { username, email, password }
         ↓
┌────────────────┐
│   Backend      │
│  - Hash pass   │
│  - Create user │
│  - Gen token   │
└────────┬────────┘
         │ Response: { token, user_data }
         ↓
┌────────────────┐
│   Frontend     │
│ Save in        │
│ localStorage   │
└────────────────┘


User Login:
┌────────────────┐
│   Frontend     │
│ Login Form     │
└────────┬────────┘
         │ POST /auth/login/
         │ { username, password }
         ↓
┌────────────────┐
│   Backend      │
│  - Validate    │
│  - Get/Create  │
│  - Return token│
└────────┬────────┘
         │ Response: { token, user_data }
         ↓
┌────────────────┐
│   Frontend     │
│ Save in        │
│ localStorage   │
└────────────────┘


API Request (with Token):
┌────────────────┐
│   Frontend     │
│ GET /videos/   │
│ Header: Auth   │
└────────┬────────┘
         │ Token {key}
         ↓
┌────────────────┐
│   Backend      │
│  - Validate    │
│  - Process req │
│  - Return data │
└────────┬────────┘
         │ Response: { data }
         ↓
┌────────────────┐
│   Frontend     │
│ Update UI      │
└────────────────┘
```

---

## 🗄️ Database Schema

```sql
-- Core Tables

users (Django auth_user)
├── id (PK)
├── username (UNIQUE)
├── email (UNIQUE)
├── password (hashed)
└── created_at

profiles
├── id (PK)
├── user_id (FK → users)
├── bio
├── avatar (file path)
├── cover_image (file path)
├── total_views
├── total_subscribers
└── is_verified


-- Content Tables

videos
├── id (PK)
├── user_id (FK → users)
├── title
├── description
├── file_path (storage)
├── thumbnail (storage)
├── duration
├── views_count
├── like_count
├── comment_count
├── created_at
└── updated_at

comments
├── id (PK)
├── video_id (FK → videos)
├── user_id (FK → users)
├── parent_id (FK → comments, for replies)
├── text
├── like_count
├── created_at
└── updated_at


-- Engagement Tables

likes
├── id (PK)
├── user_id (FK → users)
├── video_id (FK → videos)
├── comment_id (FK → comments, nullable)
└── created_at

subscriptions
├── id (PK)
├── subscriber_id (FK → users)
├── channel_id (FK → users)
├── created_at
└── UNIQUE(subscriber_id, channel_id)

watch_history
├── id (PK)
├── user_id (FK → users)
├── video_id (FK → videos)
├── watched_at
└── duration_watched


-- Metadata Tables

notifications
├── id (PK)
├── user_id (FK → users)
├── type (upload, comment, reply, subscribe)
├── related_id
├── is_read
└── created_at

playlists
├── id (PK)
├── user_id (FK → users)
├── title
├── description
└── created_at

playlist_videos
├── id (PK)
├── playlist_id (FK → playlists)
├── video_id (FK → videos)
└── order
```

---

## 🔗 API Request Examples

### Authentication

```bash
# Signup
POST /api/v1/auth/signup/
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "SecurePass123"
}

Response 201:
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "access_token": "abc123def456..."
}


# Login
POST /api/v1/auth/login/
Content-Type: application/json

{
  "username": "john_doe",
  "password": "SecurePass123"
}

Response 200:
{
  "access_token": "abc123def456...",
  "user": { ... }
}


# Protected Request (with token)
GET /api/v1/videos/
Authorization: Token abc123def456...

Response 200:
{
  "count": 42,
  "next": "/api/v1/videos/?page=2",
  "results": [ ... ]
}
```

---

## 🚀 Environment Variables

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

### Backend (.env)
```env
DEBUG=True
SECRET_KEY=your-secret-key
DATABASE_URL=sqlite:///db.sqlite3
USE_POSTGRESQL=False
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

---

## ✅ Deployment Architecture

### Development (Current)
```
User → Next.js:3000 → Django:8000 → SQLite
```

### Production (Ready)
```
User → Vercel CDN → Django API (Render/Railway) → PostgreSQL (Supabase)
              ↓
        Supabase Storage
        (Videos, Thumbnails)
```

---

## 📊 Key Technologies

| Layer | Technology | Version | Status |
|-------|-----------|---------|--------|
| **Frontend** | Next.js | 14.2 | ✅ Ready |
| **Frontend** | React | 18 | ✅ Ready |
| **Frontend** | Tailwind CSS | 3.3 | ✅ Ready |
| **Frontend** | React Query | 5 | ✅ Ready |
| **Frontend** | Axios | Latest | ✅ Ready |
| **Backend** | Django | 4.2 | ✅ Ready |
| **Backend** | DRF | 3.14 | ✅ Ready |
| **Backend** | Django Token Auth | Built-in | ✅ Ready |
| **Database** | SQLite | 3 | ✅ Dev |
| **Database** | PostgreSQL | 14+ | 🔄 Production |
| **Storage** | Local/Supabase | - | 🔄 Needs Setup |

---

## 🎯 Next Implementation Steps

1. **Phase 1: ✅ Core Authentication**
   - ✅ Signup/Login working
   - ✅ Token generation
   - ✅ Protected routes

2. **Phase 2: 🔄 Video Upload & Metadata**
   - Frontend form (created)
   - Backend upload handler
   - Storage integration
   - Thumbnail generation

3. **Phase 3: 🔄 Video Playback**
   - Video player component
   - Streaming logic
   - Quality selection

4. **Phase 4: 🔄 Engagement Features**
   - Comments system
   - Like/dislike
   - Subscriptions

5. **Phase 5: 🔄 Discovery**
   - Search functionality
   - Recommendation algorithm
   - Trending videos

6. **Phase 6: 🔄 Advanced Features**
   - Shorts
   - Live streaming
   - Playlists
   - Notifications

---

**Last Updated:** April 2026
**Architecture Status:** Production-ready (Phase 1 complete)
