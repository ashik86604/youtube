-- YouTube Clone - Supabase PostgreSQL Schema
-- ✅ Compatible with Supabase - No Django Dependencies
-- Use this file directly in Supabase SQL Editor

-- ============================================
-- EXTENSIONS
-- ============================================

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- ============================================
-- USERS & PROFILES
-- ============================================

CREATE TABLE IF NOT EXISTS auth_service_userprofile (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    username VARCHAR(150) UNIQUE NOT NULL,
    email VARCHAR(254) UNIQUE NOT NULL,
    first_name VARCHAR(30) DEFAULT '',
    last_name VARCHAR(150) DEFAULT '',
    password_hash VARCHAR(255) DEFAULT '',
    
    -- Profile Fields
    bio TEXT DEFAULT '',
    avatar VARCHAR(500) DEFAULT '',
    cover_image VARCHAR(500) DEFAULT '',
    
    -- Statistics
    total_views BIGINT DEFAULT 0,
    total_subscribers INTEGER DEFAULT 0,
    total_videos INTEGER DEFAULT 0,
    
    -- Settings
    is_verified BOOLEAN DEFAULT FALSE,
    is_creator BOOLEAN DEFAULT FALSE,
    is_active BOOLEAN DEFAULT TRUE,
    allow_comments BOOLEAN DEFAULT TRUE,
    allow_messages BOOLEAN DEFAULT TRUE,
    
    -- Timestamps
    date_joined TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ============================================
-- CHANNELS
-- ============================================

CREATE TABLE IF NOT EXISTS auth_service_channel (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    creator_id UUID UNIQUE NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    
    -- Channel Info
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    description TEXT DEFAULT '',
    avatar VARCHAR(500) DEFAULT '',
    cover_image VARCHAR(500) DEFAULT '',
    
    -- Settings
    is_monetized BOOLEAN DEFAULT FALSE,
    is_brand_account BOOLEAN DEFAULT FALSE,
    
    -- Statistics
    subscriber_count INTEGER DEFAULT 0,
    video_count INTEGER DEFAULT 0,
    total_views BIGINT DEFAULT 0,
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ============================================
-- SUBSCRIPTIONS
-- ============================================

CREATE TABLE IF NOT EXISTS auth_service_subscription (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    subscriber_id UUID NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    channel_id UUID NOT NULL REFERENCES auth_service_channel(id) ON DELETE CASCADE,
    
    notification_enabled BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    UNIQUE(subscriber_id, channel_id)
);

-- ============================================
-- CATEGORIES & TAGS
-- ============================================

CREATE TABLE IF NOT EXISTS video_service_category (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) UNIQUE NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    description TEXT DEFAULT '',
    icon_url VARCHAR(500) DEFAULT '',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS video_service_videotag (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(50) UNIQUE NOT NULL,
    slug VARCHAR(50) UNIQUE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ============================================
-- VIDEOS
-- ============================================

CREATE TABLE IF NOT EXISTS video_service_video (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    channel_id UUID NOT NULL REFERENCES auth_service_channel(id) ON DELETE CASCADE,
    category_id UUID REFERENCES video_service_category(id) ON DELETE SET NULL,
    
    -- Metadata
    title VARCHAR(100) NOT NULL,
    description TEXT DEFAULT '',
    video_url VARCHAR(500) NOT NULL,
    thumbnail_url VARCHAR(500) DEFAULT '',
    duration INTEGER DEFAULT 0,
    resolution VARCHAR(20) DEFAULT '1080p',
    
    -- Status & Settings
    status VARCHAR(20) DEFAULT 'draft',
    is_monetized BOOLEAN DEFAULT FALSE,
    allow_comments BOOLEAN DEFAULT TRUE,
    allow_likes BOOLEAN DEFAULT TRUE,
    
    -- Statistics
    views BIGINT DEFAULT 0,
    likes INTEGER DEFAULT 0,
    dislikes INTEGER DEFAULT 0,
    comment_count INTEGER DEFAULT 0,
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    published_at TIMESTAMP WITH TIME ZONE
);

-- Many-to-Many: Videos & Tags
CREATE TABLE IF NOT EXISTS video_service_video_tags (
    id BIGSERIAL PRIMARY KEY,
    video_id UUID NOT NULL REFERENCES video_service_video(id) ON DELETE CASCADE,
    videotag_id UUID NOT NULL REFERENCES video_service_videotag(id) ON DELETE CASCADE,
    UNIQUE(video_id, videotag_id)
);

-- ============================================
-- SHORTS (Vertical Videos)
-- ============================================

CREATE TABLE IF NOT EXISTS video_service_shorts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    channel_id UUID NOT NULL REFERENCES auth_service_channel(id) ON DELETE CASCADE,
    
    -- Metadata
    title VARCHAR(100) NOT NULL,
    description TEXT DEFAULT '',
    video_url VARCHAR(500) NOT NULL,
    thumbnail_url VARCHAR(500) DEFAULT '',
    duration INTEGER DEFAULT 0,
    
    -- Status
    status VARCHAR(20) DEFAULT 'draft',
    
    -- Statistics
    views BIGINT DEFAULT 0,
    likes INTEGER DEFAULT 0,
    shares INTEGER DEFAULT 0,
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    published_at TIMESTAMP WITH TIME ZONE
);

-- Many-to-Many: Shorts & Tags
CREATE TABLE IF NOT EXISTS video_service_shorts_tags (
    id BIGSERIAL PRIMARY KEY,
    shorts_id UUID NOT NULL REFERENCES video_service_shorts(id) ON DELETE CASCADE,
    videotag_id UUID NOT NULL REFERENCES video_service_videotag(id) ON DELETE CASCADE,
    UNIQUE(shorts_id, videotag_id)
);

-- ============================================
-- LIKES & REACTIONS
-- ============================================

CREATE TABLE IF NOT EXISTS video_service_like (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    content_type VARCHAR(50) NOT NULL,
    object_id UUID NOT NULL,
    user_id UUID NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    like_type VARCHAR(10) CHECK (like_type IN ('like', 'dislike')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, content_type, object_id)
);

-- ============================================
-- WATCH HISTORY
-- ============================================

CREATE TABLE IF NOT EXISTS video_service_watchhistory (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    video_id UUID NOT NULL REFERENCES video_service_video(id) ON DELETE CASCADE,
    
    watch_duration INTEGER DEFAULT 0,
    resume_position INTEGER DEFAULT 0,
    completed BOOLEAN DEFAULT FALSE,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    last_watched TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    UNIQUE(user_id, video_id)
);

-- ============================================
-- COMMENTS
-- ============================================

CREATE TABLE IF NOT EXISTS comment_service_comment (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    video_id UUID NOT NULL REFERENCES video_service_video(id) ON DELETE CASCADE,
    author_id UUID NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    parent_comment_id UUID REFERENCES comment_service_comment(id) ON DELETE CASCADE,
    
    -- Content
    text TEXT NOT NULL,
    
    -- Statistics
    likes INTEGER DEFAULT 0,
    dislikes INTEGER DEFAULT 0,
    reply_count INTEGER DEFAULT 0,
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ============================================
-- COMMENT LIKES
-- ============================================

CREATE TABLE IF NOT EXISTS comment_service_commentlike (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    comment_id UUID NOT NULL REFERENCES comment_service_comment(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    like_type VARCHAR(10) CHECK (like_type IN ('like', 'dislike')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(comment_id, user_id)
);

-- ============================================
-- NOTIFICATIONS
-- ============================================

CREATE TABLE IF NOT EXISTS notification_service_notification (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    recipient_id UUID NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    actor_id UUID REFERENCES auth_service_userprofile(id) ON DELETE SET NULL,
    
    -- Content
    notification_type VARCHAR(20) CHECK (notification_type IN ('new_upload', 'comment', 'reply', 'like', 'subscription', 'mention', 'system')),
    title VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    
    -- Related Objects
    video_id UUID REFERENCES video_service_video(id) ON DELETE CASCADE,
    channel_id UUID REFERENCES auth_service_channel(id) ON DELETE CASCADE,
    comment_id UUID REFERENCES comment_service_comment(id) ON DELETE CASCADE,
    
    -- Status
    is_read BOOLEAN DEFAULT FALSE,
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    read_at TIMESTAMP WITH TIME ZONE
);

-- ============================================
-- NOTIFICATION PREFERENCES
-- ============================================

CREATE TABLE IF NOT EXISTS notification_service_notificationpreference (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID UNIQUE NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    
    -- Notification Toggles
    new_uploads BOOLEAN DEFAULT TRUE,
    comments BOOLEAN DEFAULT TRUE,
    replies BOOLEAN DEFAULT TRUE,
    likes BOOLEAN DEFAULT TRUE,
    subscriptions BOOLEAN DEFAULT TRUE,
    mentions BOOLEAN DEFAULT TRUE,
    
    -- Channels
    email_notifications BOOLEAN DEFAULT FALSE,
    push_notifications BOOLEAN DEFAULT FALSE,
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ============================================
-- INDEXES (Performance Optimization)
-- ============================================

-- User Profile Indexes
CREATE INDEX idx_userprofile_username ON auth_service_userprofile(username);
CREATE INDEX idx_userprofile_email ON auth_service_userprofile(email);
CREATE INDEX idx_userprofile_is_creator ON auth_service_userprofile(is_creator);

-- Channel Indexes
CREATE INDEX idx_channel_creator_id ON auth_service_channel(creator_id);
CREATE INDEX idx_channel_slug ON auth_service_channel(slug);
CREATE INDEX idx_channel_subscriber_count ON auth_service_channel(subscriber_count DESC);

-- Subscription Indexes
CREATE INDEX idx_subscription_subscriber ON auth_service_subscription(subscriber_id);
CREATE INDEX idx_subscription_channel ON auth_service_subscription(channel_id);

-- Video Indexes
CREATE INDEX idx_video_channel_id ON video_service_video(channel_id);
CREATE INDEX idx_video_status ON video_service_video(status);
CREATE INDEX idx_video_published_at ON video_service_video(published_at DESC);
CREATE INDEX idx_video_views ON video_service_video(views DESC);
CREATE INDEX idx_video_category ON video_service_video(category_id);

-- Watch History Indexes
CREATE INDEX idx_watchhistory_user ON video_service_watchhistory(user_id, last_watched DESC);
CREATE INDEX idx_watchhistory_video ON video_service_watchhistory(video_id);

-- Shorts Indexes
CREATE INDEX idx_shorts_channel ON video_service_shorts(channel_id);
CREATE INDEX idx_shorts_status ON video_service_shorts(status);
CREATE INDEX idx_shorts_published ON video_service_shorts(published_at DESC);
CREATE INDEX idx_shorts_views ON video_service_shorts(views DESC);

-- Comment Indexes
CREATE INDEX idx_comment_video ON comment_service_comment(video_id, created_at DESC);
CREATE INDEX idx_comment_parent ON comment_service_comment(parent_comment_id, created_at DESC);
CREATE INDEX idx_comment_author ON comment_service_comment(author_id);

-- Notification Indexes
CREATE INDEX idx_notification_recipient ON notification_service_notification(recipient_id, created_at DESC);
CREATE INDEX idx_notification_unread ON notification_service_notification(recipient_id, is_read);

-- ============================================
-- ANALYTICS VIEWS
-- ============================================

-- Top Videos by Views
CREATE OR REPLACE VIEW top_videos_view AS
SELECT 
    v.id,
    v.title,
    v.views,
    c.name as channel_name,
    v.published_at,
    v.created_at
FROM video_service_video v
JOIN auth_service_channel c ON v.channel_id = c.id
WHERE v.status = 'published'
ORDER BY v.views DESC
LIMIT 100;

-- Active Channels
CREATE OR REPLACE VIEW active_channels_view AS
SELECT 
    c.id,
    c.name,
    c.slug,
    c.subscriber_count,
    c.video_count,
    c.total_views,
    COUNT(v.id) as recent_videos
FROM auth_service_channel c
LEFT JOIN video_service_video v ON c.id = v.channel_id AND v.created_at > NOW() - INTERVAL '30 days'
GROUP BY c.id, c.name, c.slug, c.subscriber_count, c.video_count, c.total_views
ORDER BY c.subscriber_count DESC;

-- ============================================
-- SCHEMA COMPLETE ✅
-- ============================================
