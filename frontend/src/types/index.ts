'use client'

export interface User {
  id: string
  username: string
  email: string
  first_name: string
  last_name: string
}

export interface UserProfile {
  id: string
  user: User
  bio: string
  avatar: string
  cover_image: string
  total_views: number
  total_subscribers: number
  total_videos: number
  is_verified: boolean
  is_creator: boolean
  created_at: string
}

export interface Channel {
  id: string
  creator: UserProfile
  name: string
  slug: string
  description: string
  avatar: string
  subscriber_count: number
  video_count: number
  created_at: string
}

export interface Video {
  id: string
  channel: Channel
  title: string
  description: string
  category: string
  tags: string[]
  video_url: string
  thumbnail_url: string
  duration: number
  status: 'draft' | 'processing' | 'published' | 'private'
  views: number
  likes: number
  dislikes: number
  comment_count: number
  created_at: string
  published_at: string
}

export interface Comment {
  id: string
  author: UserProfile
  text: string
  parent_comment: string | null
  likes: number
  dislikes: number
  reply_count: number
  replies: Comment[]
  created_at: string
}

export interface Notification {
  id: string
  title: string
  message: string
  notification_type: string
  is_read: boolean
  created_at: string
}
