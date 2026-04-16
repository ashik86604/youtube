'use client'

import { useEffect, useState } from 'react'
import { useSearchParams } from 'next/navigation'
import { videoAPI } from '@/services/api'
import VideoCard from '@/components/VideoCard'
import { Video } from '@/types'
import toast from 'react-hot-toast'

export default function SearchPage() {
  const searchParams = useSearchParams()
  const query = searchParams.get('q') || ''
  const [videos, setVideos] = useState<Video[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (query) {
      searchVideos()
    }
  }, [query])

  const searchVideos = async () => {
    try {
      setLoading(true)
      const response = await videoAPI.search(query)
      setVideos(response.data.results || [])
    } catch (error) {
      toast.error('Failed to search videos')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-white dark:bg-dark-900 pt-20">
      <div className="max-w-7xl mx-auto px-4">
        <h1 className="text-3xl font-bold mb-8">Search results for "{query}"</h1>

        {loading ? (
          <div className="text-center py-12">Loading...</div>
        ) : videos.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-gray-600 dark:text-gray-400">No videos found</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {videos.map((video) => (
              <VideoCard key={video.id} video={video} />
            ))}
          </div>
        )}
      </div>
    </div>
  )
}
