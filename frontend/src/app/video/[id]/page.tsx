'use client'

import { useState, useEffect } from 'react'
import { useParams } from 'next/navigation'
import { videoAPI, commentAPI } from '@/services/api'
import { useVideo, useComments, useCreateComment } from '@/hooks/useAPI'
import ReactPlayer from 'react-player'
import toast from 'react-hot-toast'
import { FiThumbsUp, FiThumbsDown } from 'react-icons/fi'

export default function VideoPage() {
  const params = useParams()
  const videoId = params.id as string
  const { data: video, isLoading } = useVideo(videoId)
  const { data: commentsData } = useComments(videoId)
  const createCommentMutation = useCreateComment()
  const [commentText, setCommentText] = useState('')

  const handleLike = async (likeType: string) => {
    try {
      await videoAPI.likeVideo(videoId, likeType)
      toast.success(`${likeType === 'like' ? 'Liked' : 'Disliked'} video`)
    } catch (error) {
      toast.error('Failed to like video')
    }
  }

  const handleCommentSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (!commentText.trim()) return

    createCommentMutation.mutate(
      { videoId, text: commentText },
      {
        onSuccess: () => {
          setCommentText('')
          toast.success('Comment posted!')
        },
        onError: () => {
          toast.error('Failed to post comment')
        },
      }
    )
  }

  if (isLoading) return <div className="min-h-screen flex items-center justify-center">Loading video...</div>
  if (!video) return <div className="min-h-screen flex items-center justify-center">Video not found</div>

  return (
    <div className="min-h-screen bg-white dark:bg-dark-900 pt-20">
      <div className="max-w-6xl mx-auto px-4 py-8">
        {/* Video Player */}
        <div className="aspect-video bg-black rounded-lg overflow-hidden mb-6">
          {video.video_url ? (
            <ReactPlayer
              url={video.video_url}
              width="100%"
              height="100%"
              controls
              playing
            />
          ) : (
            <div className="w-full h-full flex items-center justify-center text-white">
              Video not available
            </div>
          )}
        </div>

        {/* Video Info */}
        <div className="space-y-4 mb-8 border-b border-gray-200 dark:border-dark-700 pb-6">
          <h1 className="text-3xl font-bold">{video.title}</h1>
          
          <div className="flex items-center justify-between">
            <div>
              <p className="font-semibold">{video.channel?.name}</p>
              <p className="text-sm text-gray-600 dark:text-gray-400">
                {video.views} views
              </p>
            </div>
            <div className="flex gap-2">
              <button
                onClick={() => handleLike('like')}
                className="flex items-center gap-2 px-4 py-2 border border-gray-300 dark:border-dark-600 rounded-full hover:bg-gray-100 dark:hover:bg-dark-700"
              >
                <FiThumbsUp /> Like
              </button>
              <button
                onClick={() => handleLike('dislike')}
                className="flex items-center gap-2 px-4 py-2 border border-gray-300 dark:border-dark-600 rounded-full hover:bg-gray-100 dark:hover:bg-dark-700"
              >
                <FiThumbsDown /> Dislike
              </button>
            </div>
          </div>

          <p className="text-gray-700 dark:text-gray-300">{video.description}</p>
        </div>

        {/* Comments Section */}
        <div className="space-y-6">
          <h2 className="text-2xl font-bold">Comments</h2>

          {/* Comment Form */}
          <form onSubmit={handleCommentSubmit} className="space-y-4">
            <textarea
              value={commentText}
              onChange={(e) => setCommentText(e.target.value)}
              placeholder="Add a comment..."
              rows={3}
              className="w-full px-4 py-2 border border-gray-300 dark:border-dark-600 rounded-lg bg-white dark:bg-dark-800 outline-none focus:border-blue-500 resize-none"
            />
            <button
              type="submit"
              disabled={createCommentMutation.isPending || !commentText.trim()}
              className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-2 rounded-lg font-semibold disabled:opacity-50"
            >
              {createCommentMutation.isPending ? 'Posting...' : 'Post Comment'}
            </button>
          </form>

          {/* Comments List */}
          <div className="space-y-4">
            {commentsData?.results?.map((comment: any) => (
              <div key={comment.id} className="p-4 bg-gray-50 dark:bg-dark-800 rounded-lg">
                <p className="font-semibold">{comment.author?.username}</p>
                <p className="text-gray-700 dark:text-gray-300 mt-1">{comment.text}</p>
                <p className="text-xs text-gray-500 mt-2">
                  {new Date(comment.created_at).toLocaleString()}
                </p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}
