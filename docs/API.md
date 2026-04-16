# API Documentation

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication
All endpoints except public ones require JWT Bearer token in the `Authorization` header:
```
Authorization: Bearer <access_token>
```

---

## Auth Service (`/auth/`)

### 1. User Signup
**POST** `/auth/signup/`

Request:
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "SecurePassword123",
  "first_name": "John",
  "last_name": "Doe"
}
```

Response (201):
```json
{
  "user": {
    "id": "uuid",
    "bio": "",
    "avatar": "",
    "is_creator": false,
    "created_at": "2024-01-01T00:00:00Z"
  },
  "refresh": "refresh_token",
  "access": "access_token"
}
```

---

### 2. User Login
**POST** `/auth/login/`

Request:
```json
{
  "username": "john_doe",
  "password": "SecurePassword123"
}
```

Response (200):
```json
{
  "user": {...},
  "refresh": "refresh_token",
  "access": "access_token"
}
```

---

### 3. Get Current User Profile
**GET** `/auth/profiles/me/`

Headers: ✅ Authentication Required

Response (200):
```json
{
  "id": "uuid",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com"
  },
  "bio": "Software developer",
  "avatar": "https://...",
  "total_views": 5000,
  "total_subscribers": 50,
  "total_videos": 10,
  "is_creator": true,
  "created_at": "2024-01-01T00:00:00Z"
}
```

---

### 4. Update User Profile
**PUT** `/auth/profiles/update_profile/`

Headers: ✅ Authentication Required

Request:
```json
{
  "bio": "Updated bio",
  "avatar": "https://..."
}
```

Response (200): Updated profile object

---

### 5. Create Channel
**POST** `/auth/channels/create_channel/`

Headers: ✅ Authentication Required

Request:
```json
{
  "name": "My Channel",
  "description": "Welcome to my channel!"
}
```

Response (201):
```json
{
  "id": "uuid",
  "name": "My Channel",
  "slug": "my-channel",
  "description": "Welcome to my channel!",
  "subscriber_count": 0,
  "video_count": 0,
  "created_at": "2024-01-01T00:00:00Z"
}
```

---

### 6. Get My Channel
**GET** `/auth/channels/my_channel/`

Headers: ✅ Authentication Required

Response (200): Channel object

---

### 7. Get Channel by Slug
**GET** `/auth/channels/{slug}/`

Response (200): Channel object with creator info

---

### 8. Subscribe to Channel
**POST** `/auth/subscriptions/subscribe/`

Headers: ✅ Authentication Required

Request:
```json
{
  "channel_id": "uuid"
}
```

Response (201): `{"message": "Subscribed successfully"}`

---

### 9. Unsubscribe from Channel
**POST** `/auth/subscriptions/unsubscribe/`

Headers: ✅ Authentication Required

Request:
```json
{
  "channel_id": "uuid"
}
```

Response (200): `{"message": "Unsubscribed successfully"}`

---

### 10. Get My Subscriptions
**GET** `/auth/subscriptions/my_subscriptions/`

Headers: ✅ Authentication Required

Response (200):
```json
{
  "count": 5,
  "subscriptions": [...]
}
```

---

## Video Service (`/videos/`)

### 1. List Videos
**GET** `/videos/`

Query Parameters:
- `page` (optional): Page number (default: 1)
- `limit` (optional): Items per page (default: 20)

Response (200):
```json
{
  "count": 100,
  "next": "...",
  "previous": null,
  "results": [
    {
      "id": "uuid",
      "title": "Amazing Video",
      "description": "...",
      "video_url": "https://...",
      "thumbnail_url": "https://...",
      "duration": 600,
      "views": 1000,
      "likes": 50,
      "dislikes": 2,
      "comment_count": 10,
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### 2. Get Video Details
**GET** `/videos/{id}/`

Response (200): Video object

---

### 3. Upload Video
**POST** `/videos/upload/`

Headers: ✅ Authentication Required, `Content-Type: multipart/form-data`

Request (multipart):
```
- title (string): Video title
- description (string): Video description
- video_url (file): Video file
- thumbnail_url (string, optional): Thumbnail URL
- category_id (uuid, optional): Category ID
- tag_ids (array, optional): Tag IDs
```

Response (201): Created video object

---

### 4. View Video (Record View)
**GET** `/videos/{id}/view/`

Response (200): Video object with incremented views

---

### 5. Like Video
**POST** `/videos/{id}/like/`

Headers: ✅ Authentication Required

Request:
```json
{
  "like_type": "like"  // "like" or "dislike"
}
```

Response (200): `{"message": "Video liked"}`

---

### 6. Unlike Video
**POST** `/videos/{id}/unlike/`

Headers: ✅ Authentication Required

Response (200): `{"message": "Like removed"}`

---

### 7. Get Trending Videos
**GET** `/videos/trending/`

Query Parameters:
- `limit` (optional): Number of videos (default: 20)

Response (200):
```json
[
  {
    "id": "uuid",
    "title": "Trending Video",
    ...
  }
]
```

---

### 8. Search Videos
**GET** `/videos/search/`

Query Parameters:
- `q` (required): Search query
- `category` (optional): Category slug

Response (200):
```json
{
  "count": 10,
  "results": [...]
}
```

---

### 9. Get Shorts
**GET** `/videos/shorts/`

Response (200):
```json
[
  {
    "id": "uuid",
    "title": "Short Video",
    "video_url": "https://...",
    "duration": 60,
    "views": 1000,
    ...
  }
]
```

---

## Comment Service (`/comments/`)

### 1. Get Comments for Video
**GET** `/comments/comments/`

Query Parameters:
- `video_id` (required): Video ID

Response (200):
```json
[
  {
    "id": "uuid",
    "author": {
      "id": "uuid",
      "user": {"username": "john_doe"}
    },
    "text": "Great video!",
    "likes": 5,
    "reply_count": 2,
    "replies": [...]
  }
]
```

---

### 2. Create Comment
**POST** `/comments/comments/`

Headers: ✅ Authentication Required

Request:
```json
{
  "video_id": "uuid",
  "text": "Great video!",
  "parent_comment": "uuid (optional)"
}
```

Response (201): Created comment object

---

### 3. Update Comment
**PUT** `/comments/comments/{id}/`

Headers: ✅ Authentication Required

Request:
```json
{
  "text": "Updated comment text"
}
```

Response (200): Updated comment object

---

### 4. Delete Comment
**DELETE** `/comments/comments/{id}/`

Headers: ✅ Authentication Required

Response (204): No content

---

### 5. Like Comment
**POST** `/comments/comments/{id}/like/`

Headers: ✅ Authentication Required

Request:
```json
{
  "like_type": "like"
}
```

Response (200): `{"message": "Comment liked"}`

---

### 6. Get Comment Replies
**GET** `/comments/comments/{id}/replies/`

Response (200):
```json
{
  "count": 2,
  "replies": [...]
}
```

---

## Recommendation Service (`/recommendations/`)

### 1. Get Personalized Recommendations
**GET** `/recommendations/`

Headers: ✅ Authentication Required

Query Parameters:
- `limit` (optional): Number of recommendations (default: 20)

Response (200):
```json
{
  "count": 20,
  "recommendations": [...]
}
```

---

### 2. Get Trending Videos
**GET** `/recommendations/trending/`

Query Parameters:
- `limit` (optional)
- `category` (optional): Category slug

Response (200):
```json
{
  "count": 20,
  "trending": [...]
}
```

---

### 3. Get Related Videos
**GET** `/recommendations/related/`

Query Parameters:
- `video_id` (required): Video ID
- `limit` (optional)

Response (200):
```json
{
  "count": 10,
  "related_videos": [...]
}
```

---

## Notification Service (`/notifications/`)

### 1. Get Notifications
**GET** `/notifications/`

Headers: ✅ Authentication Required

Response (200):
```json
[
  {
    "id": "uuid",
    "title": "New Upload",
    "message": "...",
    "notification_type": "new_upload",
    "is_read": false,
    "created_at": "2024-01-01T00:00:00Z"
  }
]
```

---

### 2. Get Unread Notifications
**GET** `/notifications/unread/`

Headers: ✅ Authentication Required

Response (200):
```json
{
  "unread_count": 3,
  "notifications": [...]
}
```

---

### 3. Mark Notification as Read
**POST** `/notifications/{id}/mark_as_read/`

Headers: ✅ Authentication Required

Response (200): Updated notification object

---

### 4. Mark All as Read
**POST** `/notifications/mark_all_as_read/`

Headers: ✅ Authentication Required

Response (200): `{"message": "3 notifications marked as read", "count": 3}`

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Invalid request data",
  "details": {...}
}
```

### 401 Unauthorized
```json
{
  "error": "Authentication required"
}
```

### 403 Forbidden
```json
{
  "error": "You don't have permission to perform this action"
}
```

### 404 Not Found
```json
{
  "error": "Resource not found"
}
```

### 500 Internal Server Error
```json
{
  "error": "Internal server error"
}
```

---

## Rate Limiting

Anonymous users: 100 requests/hour
Authenticated users: 1000 requests/hour

Rate limit info is included in response headers:
- `X-RateLimit-Limit`
- `X-RateLimit-Remaining`
- `X-RateLimit-Reset`
