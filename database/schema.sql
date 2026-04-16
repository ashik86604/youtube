-- YouTube Clone Database Schema
-- Supabase PostgreSQL Database Schema
-- Compatible with Supabase Auth & Django

-- Create Extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- UserProfile Table (Works with Supabase Auth)
CREATE TABLE IF NOT EXISTS auth_service_userprofile (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    username VARCHAR(150) UNIQUE NOT NULL,
    email VARCHAR(254) UNIQUE NOT NULL,
    first_name VARCHAR(30) DEFAULT '',
    last_name VARCHAR(150) DEFAULT '',
    bio TEXT DEFAULT '',
    avatar VARCHAR(500) DEFAULT '',
    cover_image VARCHAR(500) DEFAULT '',
    total_views BIGINT DEFAULT 0,
    total_subscribers INTEGER DEFAULT 0,
    total_videos INTEGER DEFAULT 0,
    is_verified BOOLEAN DEFAULT FALSE,
    is_creator BOOLEAN DEFAULT FALSE,
    allow_comments BOOLEAN DEFAULT TRUE,
    allow_messages BOOLEAN DEFAULT TRUE,
    is_active BOOLEAN DEFAULT TRUE,
    date_joined TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT positive_views CHECK (total_views >= 0),
    CONSTRAINT positive_subscribers CHECK (total_subscribers >= 0),
    CONSTRAINT positive_videos CHECK (total_videos >= 0)
);

-- Channel Table
CREATE TABLE IF NOT EXISTS auth_service_channel (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    creator_id UUID UNIQUE NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    description TEXT DEFAULT '',
    avatar VARCHAR(500) DEFAULT '',
    cover_image VARCHAR(500) DEFAULT '',
    is_monetized BOOLEAN DEFAULT FALSE,
    is_brand_account BOOLEAN DEFAULT FALSE,
    subscriber_count INTEGER DEFAULT 0,
    video_count INTEGER DEFAULT 0,
    total_views BIGINT DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT positive_subs_count CHECK (subscriber_count >= 0),
    CONSTRAINT positive_video_count CHECK (video_count >= 0)
);

-- Subscription Table
CREATE TABLE IF NOT EXISTS auth_service_subscription (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    subscriber_id UUID NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    channel_id UUID NOT NULL REFERENCES auth_service_channel(id) ON DELETE CASCADE,
    notification_enabled BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(subscriber_id, channel_id)
);

-- Category Table
CREATE TABLE IF NOT EXISTS video_service_category (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) UNIQUE NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    description TEXT DEFAULT '',
    icon_url VARCHAR(500) DEFAULT '',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- VideoTag Table
CREATE TABLE IF NOT EXISTS video_service_videotag (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(50) UNIQUE NOT NULL,
    slug VARCHAR(50) UNIQUE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Video Table
CREATE TABLE IF NOT EXISTS video_service_video (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    channel_id UUID NOT NULL REFERENCES auth_service_channel(id) ON DELETE CASCADE,
    category_id UUID REFERENCES video_service_category(id) ON DELETE SET NULL,
    title VARCHAR(100) NOT NULL,
    description TEXT DEFAULT '',
    video_url VARCHAR(500) NOT NULL,
    thumbnail_url VARCHAR(500) DEFAULT '',
    duration INTEGER DEFAULT 0,
    resolution VARCHAR(20) DEFAULT '1080p',
    status VARCHAR(20) DEFAULT 'draft' CHECK (status IN ('draft', 'processing', 'published', 'unlisted', 'private', 'deleted')),
    is_monetized BOOLEAN DEFAULT FALSE,
    allow_comments BOOLEAN DEFAULT TRUE,
    allow_likes BOOLEAN DEFAULT TRUE,
    views BIGINT DEFAULT 0,
    likes INTEGER DEFAULT 0,
    dislikes INTEGER DEFAULT 0,
    comment_count INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    published_at TIMESTAMP WITH TIME ZONE,
    CONSTRAINT positive_views_video CHECK (views >= 0),
    CONSTRAINT positive_likes_video CHECK (likes >= 0),
    CONSTRAINT positive_dislikes_video CHECK (dislikes >= 0)
);

-- Video-Tag Relationship (Many-to-Many)
CREATE TABLE IF NOT EXISTS video_service_video_tags (
    id BIGSERIAL PRIMARY KEY,
    video_id UUID NOT NULL REFERENCES video_service_video(id) ON DELETE CASCADE,
    videotag_id UUID NOT NULL REFERENCES video_service_videotag(id) ON DELETE CASCADE,
    UNIQUE(video_id, videotag_id)
);

-- Like Table (Generic for Videos and Comments)
CREATE TABLE IF NOT EXISTS video_service_like (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    content_type VARCHAR(50) NOT NULL,
    object_id UUID NOT NULL,
    user_id UUID NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    like_type VARCHAR(10) CHECK (like_type IN ('like', 'dislike')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, content_type, object_id)
);

-- WatchHistory Table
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

-- Shorts Table
CREATE TABLE IF NOT EXISTS video_service_shorts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    channel_id UUID NOT NULL REFERENCES auth_service_channel(id) ON DELETE CASCADE,
    title VARCHAR(100) NOT NULL,
    description TEXT DEFAULT '',
    video_url VARCHAR(500) NOT NULL,
    thumbnail_url VARCHAR(500) DEFAULT '',
    duration INTEGER DEFAULT 0,
    status VARCHAR(20) DEFAULT 'draft' CHECK (status IN ('draft', 'published', 'deleted')),
    views BIGINT DEFAULT 0,
    likes INTEGER DEFAULT 0,
    shares INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    published_at TIMESTAMP WITH TIME ZONE
);

-- Shorts-Tag Relationship (Many-to-Many)
CREATE TABLE IF NOT EXISTS video_service_shorts_tags (
    id BIGSERIAL PRIMARY KEY,
    shorts_id UUID NOT NULL REFERENCES video_service_shorts(id) ON DELETE CASCADE,
    videotag_id UUID NOT NULL REFERENCES video_service_videotag(id) ON DELETE CASCADE,
    UNIQUE(shorts_id, videotag_id)
);

-- Comment Table
CREATE TABLE IF NOT EXISTS comment_service_comment (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    video_id UUID NOT NULL REFERENCES video_service_video(id) ON DELETE CASCADE,
    author_id UUID NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    text TEXT NOT NULL,
    parent_comment_id UUID REFERENCES comment_service_comment(id) ON DELETE CASCADE,
    likes INTEGER DEFAULT 0,
    dislikes INTEGER DEFAULT 0,
    reply_count INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT positive_comment_likes CHECK (likes >= 0),
    CONSTRAINT positive_comment_dislikes CHECK (dislikes >= 0),
    CONSTRAINT positive_replies CHECK (reply_count >= 0)
);

-- CommentLike Table
CREATE TABLE IF NOT EXISTS comment_service_commentlike (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    comment_id UUID NOT NULL REFERENCES comment_service_comment(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    like_type VARCHAR(10) CHECK (like_type IN ('like', 'dislike')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(comment_id, user_id)
);

-- Notification Table
CREATE TABLE IF NOT EXISTS notification_service_notification (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    recipient_id UUID NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    notification_type VARCHAR(20) CHECK (notification_type IN ('new_upload', 'comment', 'reply', 'like', 'subscription', 'mention', 'system')),
    title VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    actor_id UUID REFERENCES auth_service_userprofile(id) ON DELETE SET NULL,
    video_id UUID REFERENCES video_service_video(id) ON DELETE CASCADE,
    channel_id UUID REFERENCES auth_service_channel(id) ON DELETE CASCADE,
    comment_id UUID REFERENCES comment_service_comment(id) ON DELETE CASCADE,
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    read_at TIMESTAMP WITH TIME ZONE
);

-- NotificationPreference Table
CREATE TABLE IF NOT EXISTS notification_service_notificationpreference (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID UNIQUE NOT NULL REFERENCES auth_service_userprofile(id) ON DELETE CASCADE,
    new_uploads BOOLEAN DEFAULT TRUE,
    comments BOOLEAN DEFAULT TRUE,
    replies BOOLEAN DEFAULT TRUE,
    likes BOOLEAN DEFAULT TRUE,
    subscriptions BOOLEAN DEFAULT TRUE,
    mentions BOOLEAN DEFAULT TRUE,
    email_notifications BOOLEAN DEFAULT FALSE,
    push_notifications BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create Indexes for Performance
CREATE INDEX idx_userprofile_user_id ON auth_service_userprofile(user_id);
CREATE INDEX idx_userprofile_is_creator ON auth_service_userprofile(is_creator);
CREATE INDEX idx_channel_creator_id ON auth_service_channel(creator_id);
CREATE INDEX idx_channel_slug ON auth_service_channel(slug);
CREATE INDEX idx_subscription_subscriber ON auth_service_subscription(subscriber_id);
CREATE INDEX idx_subscription_channel ON auth_service_subscription(channel_id);

CREATE INDEX idx_video_channel_id ON video_service_video(channel_id);
CREATE INDEX idx_video_status ON video_service_video(status);
CREATE INDEX idx_video_published_at ON video_service_video(published_at DESC);
CREATE INDEX idx_video_views ON video_service_video(views DESC);
CREATE INDEX idx_video_category ON video_service_video(category_id);

CREATE INDEX idx_watchhistory_user ON video_service_watchhistory(user_id, last_watched DESC);
CREATE INDEX idx_watchhistory_video ON video_service_watchhistory(video_id);

CREATE INDEX idx_shorts_channel ON video_service_shorts(channel_id);
CREATE INDEX idx_shorts_status ON video_service_shorts(status);
CREATE INDEX idx_shorts_published ON video_service_shorts(published_at DESC);

CREATE INDEX idx_comment_video ON comment_service_comment(video_id, created_at DESC);
CREATE INDEX idx_comment_parent ON comment_service_comment(parent_comment_id, created_at DESC);
CREATE INDEX idx_comment_author ON comment_service_comment(author_id);

CREATE INDEX idx_notification_recipient ON notification_service_notification(recipient_id, created_at DESC);
CREATE INDEX idx_notification_unread ON notification_service_notification(recipient_id, is_read);

-- Create Views for Common Queries

-- View: Top Videos by Views
CREATE OR REPLACE VIEW top_videos_view AS
SELECT 
    v.id,
    v.title,
    v.views,
    c.name as channel_name,
    v.published_at
FROM video_service_video v
JOIN auth_service_channel c ON v.channel_id = c.id
WHERE v.status = 'published'
ORDER BY v.views DESC
LIMIT 100;

-- View: Active Channels
CREATE OR REPLACE VIEW active_channels_view AS
SELECT 
    c.id,
    c.name,
    c.subscriber_count,
    c.video_count,
    c.total_views,
    COUNT(v.id) as recent_videos
FROM auth_service_channel c
LEFT JOIN video_service_video v ON c.id = v.channel_id AND v.created_at > NOW() - INTERVAL '30 days'
GROUP BY c.id
ORDER BY c.subscriber_count DESC;
