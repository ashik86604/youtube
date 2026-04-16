# YouTube Clone - Project README

A production-level YouTube clone web application built with Django, Next.js, and Supabase.

## 🎯 Features

### Core Features (MVP)
- ✅ User authentication (Signup/Login with JWT)
- ✅ User profiles and avatars
- ✅ Channel creation and management
- ✅ Video upload and streaming
- ✅ Video metadata (title, description, tags, categories)
- ✅ View count tracking
- ✅ Like/dislike system
- ✅ Comment system with nested replies
- ✅ Subscribe/unsubscribe functionality
- ✅ Watch history tracking
- ✅ Search with filtering
- ✅ Trending videos
- ✅ Personalized recommendations
- ✅ Notifications

### Advanced Features
- 🚀 Adaptive bitrate streaming (simulated)
- 🚀 Shorts (vertical video feed)
- 🚀 Playlists
- 🚀 Dark mode
- 🚀 Admin dashboard
- 🚀 Content moderation

## 📋 Tech Stack

### Backend
- **Framework**: Django 4.2 + Django REST Framework
- **Database**: PostgreSQL (via Supabase)
- **Cache**: Redis
- **Storage**: Supabase Storage
- **Auth**: Supabase Auth + JWT
- **Task Queue**: Celery (optional)

### Frontend
- **Framework**: Next.js 14 with React 18
- **Styling**: Tailwind CSS
- **State Management**: Zustand
- **Data Fetching**: React Query, Axios
- **UI Components**: React Icons, Custom components

### Deployment
- **Backend**: Render, Railway, or AWS
- **Frontend**: Vercel
- **Database**: Supabase (PostgreSQL + Auth)
- **Storage**: Supabase Storage

## 📁 Project Structure

```
youtube-clone/
├── backend/
│   ├── config/              # Django configuration
│   ├── apps/
│   │   ├── auth_service/    # User & Channel management
│   │   ├── video_service/   # Videos & Streaming
│   │   ├── comment_service/ # Comments & Replies
│   │   ├── recommendation_service/
│   │   └── notification_service/
│   ├── core/                # Shared utilities
│   ├── tests/               # Test files
│   ├── manage.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── app/            # Next.js pages & layouts
│   │   ├── components/     # React components
│   │   ├── services/       # API services
│   │   ├── hooks/          # Custom hooks
│   │   ├── context/        # Zustand stores
│   │   ├── types/          # TypeScript types
│   │   └── utils/          # Utilities
│   ├── public/             # Static files
│   ├── package.json
│   └── next.config.js
├── database/
│   └── schema.sql          # Supabase schema
├── docker-compose.yml      # Local development
├── SETUP.md               # Setup instructions
├── API.md                 # API documentation
└── README.md              # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+ (or Supabase)
- Redis
- Git

### Backend Setup

1. **Clone & navigate**
   ```bash
   git clone <repo-url>
   cd youtube-clone/backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your credentials
   ```

5. **Setup database**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Run server**
   ```bash
   python manage.py runserver
   # Visit: http://localhost:8000/admin
   ```

### Frontend Setup

1. **Navigate & install**
   ```bash
   cd frontend
   npm install
   ```

2. **Configure environment**
   ```bash
   cp .env.example .env.local
   ```

3. **Run dev server**
   ```bash
   npm run dev
   # Visit: http://localhost:3000
   ```

### Docker Setup

```bash
docker-compose up --build

# Services:
# Backend: http://localhost:8000
# Frontend: http://localhost:3000
# Database: postgres://postgres:postgres@db:5432/youtube_clone
```

## 📚 API Endpoints

### Authentication
- `POST /auth/signup/` - Register
- `POST /auth/login/` - Login
- `GET /auth/profiles/me/` - Get current profile

### Videos
- `GET /videos/` - List videos
- `POST /videos/upload/` - Upload video
- `GET /videos/{id}/` - Get video details
- `GET /videos/trending/` - Trending videos
- `GET /videos/search/` - Search videos

### Comments
- `GET /comments/comments/` - Get comments
- `POST /comments/comments/` - Create comment
- `POST /comments/{id}/like/` - Like comment

### Subscriptions
- `POST /auth/subscriptions/subscribe/` - Subscribe
- `GET /auth/subscriptions/my_subscriptions/` - My subscriptions

### Recommendations
- `GET /recommendations/` - Get recommendations
- `GET /recommendations/trending/` - Trending
- `GET /recommendations/related/` - Related videos

### Notifications
- `GET /notifications/` - Get notifications
- `POST /notifications/{id}/mark_as_read/` - Mark as read

See [API.md](./docs/API.md) for complete documentation.

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest                    # Run all tests
pytest -v               # Verbose output
pytest --cov           # With coverage
```

### Frontend Tests
```bash
cd frontend
npm test                # Run tests
npm run test:watch     # Watch mode
```

## 📦 Deployment

### Backend (Render/Railway)

1. **Create account** on Render or Railway
2. **Connect GitHub repo**
3. **Configure environment variables**
4. **Set build command**: `pip install -r requirements.txt && python manage.py migrate`
5. **Deploy**

### Frontend (Vercel)

1. **Connect GitHub repo**
2. **Configure environment variables**
3. **Deploy** (automatic on git push)

### Database (Supabase)

1. **Create project** at https://supabase.com
2. **Apply schema** from `database/schema.sql`
3. **Get credentials** from project settings
4. **Update environment variables** in backend and frontend

## 🔧 Configuration

### Environment Variables

**Backend (.env)**
```
DEBUG=False
DJANGO_SECRET_KEY=your-secret-key
DATABASE_URL=postgresql://...
SUPABASE_URL=https://...
SUPABASE_ANON_KEY=...
REDIS_URL=redis://...
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

**Frontend (.env.local)**
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_SUPABASE_URL=https://...
NEXT_PUBLIC_SUPABASE_ANON_KEY=...
```

## 📊 Database Schema

### Main Tables
- `users` - Django auth users
- `auth_service_userprofile` - Extended user profiles
- `auth_service_channel` - Creator channels
- `auth_service_subscription` - Channel subscriptions
- `video_service_video` - Videos metadata
- `video_service_shorts` - Short videos
- `comment_service_comment` - Comments with replies
- `notification_service_notification` - User notifications
- `video_service_watchhistory` - Watch history
- `video_service_like` - Likes on videos/comments

## 🔐 Security

- ✅ JWT authentication with Supabase
- ✅ CORS protection
- ✅ Rate limiting
- ✅ SQL injection prevention (ORM)
- ✅ CSRF protection
- ✅ Secure headers
- ✅ Password hashing (bcrypt)

## 📈 Scalability

- **Horizontal scaling**: Stateless Django apps
- **Caching**: Redis for frequent queries
- **CDN**: Supabase Storage with CDN
- **Database**: PostgreSQL with indexes
- **Async tasks**: Celery for background jobs
- **Load balancing**: Configured in deployment

## 🤝 Contributing

1. Fork the repo
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push branch: `git push origin feature/amazing-feature`
5. Open Pull Request

## 📝 License

MIT License - feel free to use this project

## 🆘 Support

- 📖 [Setup Guide](./SETUP.md)
- 📚 [API Documentation](./docs/API.md)
- 🐛 [GitHub Issues](https://github.com/yourusername/youtube-clone/issues)

## 🎓 Learning Resources

This project demonstrates:
- Microservices architecture
- RESTful API design
- JWT authentication
- Video streaming
- Real-time notifications
- Database design with relationships
- Frontend best practices with Next.js
- Deployment strategies
- Testing and CI/CD

## 🚀 Future Enhancements

- [ ] WebSocket for real-time notifications
- [ ] Video transcoding with different qualities
- [ ] Machine learning recommendations
- [ ] Live streaming support
- [ ] Payment integration (Stripe)
- [ ] Analytics dashboard
- [ ] Advanced search with Elasticsearch
- [ ] Mobile app (React Native)
- [ ] API rate limiting with Redis
- [ ] CDN integration for faster delivery

---

**Happy Coding! 🎬**
