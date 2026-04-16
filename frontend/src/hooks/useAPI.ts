import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { videoAPI, commentAPI, subscriptionAPI, shortsAPI } from '@/services/api'

export const useVideos = (params?: any) => {
  return useQuery({
    queryKey: ['videos', params],
    queryFn: () => videoAPI.getVideos(params),
  })
}

export const useVideo = (id: string) => {
  return useQuery({
    queryKey: ['video', id],
    queryFn: () => videoAPI.getVideo(id),
    enabled: !!id,
  })
}

export const useLikeVideo = () => {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: ({ videoId, likeType }: { videoId: string; likeType: string }) =>
      videoAPI.likeVideo(videoId, likeType),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['videos'] })
    },
  })
}

export const useComments = (videoId: string) => {
  return useQuery({
    queryKey: ['comments', videoId],
    queryFn: () => commentAPI.getComments(videoId),
    enabled: !!videoId,
  })
}

export const useCreateComment = () => {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: ({ videoId, text, parentId }: { videoId: string; text: string; parentId?: string }) =>
      commentAPI.createComment(videoId, text, parentId),
    onSuccess: (_, { videoId }) => {
      queryClient.invalidateQueries({ queryKey: ['comments', videoId] })
    },
  })
}

export const useSubscribe = () => {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: subscriptionAPI.subscribe,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['subscriptions'] })
    },
  })
}

export const useShorts = () => {
  return useQuery({
    queryKey: ['shorts'],
    queryFn: () => shortsAPI.getShorts(),
  })
}
