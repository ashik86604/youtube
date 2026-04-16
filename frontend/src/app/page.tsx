'use client'

import { useEffect, useState } from 'react'
import { useVideos } from '@/hooks/useAPI'
import VideoCard from '@/components/VideoCard'
import { Video } from '@/types'

export default function Home() {
  const { data, isLoading } = useVideos({ limit: 20 })
  const [videos, setVideos] = useState<Video[]>([])

  useEffect(() => {
    if (data?.results) {
      setVideos(data.results)
    }
  }, [data])

  return (
    <div className="min-h-screen bg-white dark:bg-dark-900">
      <div className="max-w-7xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold mb-8">Recommended for You</h1>
        
        {isLoading ? (
          <div className="text-center py-12">Loading videos...</div>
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
