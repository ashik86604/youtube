'use client'

import Image from 'next/image'
import Link from 'next/link'
import { Video } from '@/types'
import { formatViews, formatDate } from '@/utils/format'

interface VideoCardProps {
  video: Video
}

export default function VideoCard({ video }: VideoCardProps) {
  return (
    <Link href={`/video/${video.id}`}>
      <div className="group cursor-pointer">
        {/* Thumbnail */}
        <div className="relative w-full aspect-video bg-gray-200 dark:bg-dark-700 rounded-lg overflow-hidden mb-3">
          {video.thumbnail_url ? (
            <Image
              src={video.thumbnail_url}
              alt={video.title}
              fill
              className="object-cover group-hover:scale-105 transition-transform"
            />
          ) : (
            <div className="w-full h-full flex items-center justify-center text-gray-400">
              No thumbnail
            </div>
          )}
        </div>

        {/* Info */}
        <div className="space-y-2">
          <h3 className="font-semibold text-sm line-clamp-2 group-hover:text-gray-600 dark:group-hover:text-gray-300">
            {video.title}
          </h3>
          
          <p className="text-xs text-gray-600 dark:text-gray-400">
            {video.channel.name}
          </p>
          
          <p className="text-xs text-gray-600 dark:text-gray-400">
            {formatViews(video.views)} views • {formatDate(video.published_at)}
          </p>
        </div>
      </div>
    </Link>
  )
}
