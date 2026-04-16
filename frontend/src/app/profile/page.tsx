'use client'

import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import { authAPI } from '@/services/api'
import toast from 'react-hot-toast'
import { FiLogOut, FiUser, FiMail, FiAward } from 'react-icons/fi'

export default function ProfilePage() {
  const router = useRouter()
  const [user, setUser] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem('access_token')
    if (!token) {
      router.push('/login')
      return
    }

    fetchProfile()
  }, [])

  const fetchProfile = async () => {
    try {
      const response = await authAPI.getProfile()
      setUser(response.data)
    } catch (error) {
      toast.error('Failed to load profile')
      router.push('/login')
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    localStorage.removeItem('access_token')
    localStorage.removeItem('user')
    router.push('/login')
    toast.success('👋 Logged out successfully!')
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 via-white to-blue-50 dark:from-slate-950 dark:via-slate-900 dark:to-blue-950 flex items-center justify-center">
        <div className="text-center">
          <svg className="animate-spin h-16 w-16 text-blue-600 dark:text-blue-400 mx-auto mb-4" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
          </svg>
          <p className="text-slate-600 dark:text-slate-400">Loading profile...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-white to-blue-50 dark:from-slate-950 dark:via-slate-900 dark:to-blue-950 pt-24 pb-12">
      <div className="max-w-2xl mx-auto px-4">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl sm:text-5xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent mb-2">
            My Profile
          </h1>
          <p className="text-slate-600 dark:text-slate-400">Manage your account settings and preferences</p>
        </div>

        {/* Profile Card */}
        <div className="bg-white dark:bg-slate-800 rounded-2xl shadow-xl overflow-hidden mb-8">
          {/* Header gradient */}
          <div className="h-32 bg-gradient-to-r from-blue-500 via-purple-500 to-pink-500"></div>

          {/* Profile Info */}
          <div className="px-6 sm:px-8 py-8">
            <div className="flex items-start justify-between mb-8">
              <div>
                <h2 className="text-3xl font-bold text-slate-900 dark:text-white mb-1">{user?.username}</h2>
                <p className="text-slate-600 dark:text-slate-400">@{user?.username?.toLowerCase()}</p>
              </div>
              <div className="w-20 h-20 bg-gradient-to-br from-blue-500 to-purple-600 rounded-full flex items-center justify-center text-white text-3xl shadow-lg">
                {user?.username?.charAt(0).toUpperCase()}
              </div>
            </div>

            {/* Stats */}
            <div className="grid grid-cols-3 gap-4 mb-8 pb-8 border-b border-slate-200 dark:border-slate-700">
              <div className="text-center">
                <p className="text-2xl sm:text-3xl font-bold text-blue-600 dark:text-blue-400">{user?.total_videos || 0}</p>
                <p className="text-sm text-slate-600 dark:text-slate-400">Videos</p>
              </div>
              <div className="text-center">
                <p className="text-2xl sm:text-3xl font-bold text-purple-600 dark:text-purple-400">{user?.total_subscribers || 0}</p>
                <p className="text-sm text-slate-600 dark:text-slate-400">Subscribers</p>
              </div>
              <div className="text-center">
                <p className="text-2xl sm:text-3xl font-bold text-pink-600 dark:text-pink-400">{user?.total_views || 0}</p>
                <p className="text-sm text-slate-600 dark:text-slate-400">Views</p>
              </div>
            </div>

            {/* Details */}
            <div className="space-y-4">
              <div className="flex items-center gap-3 p-4 bg-slate-50 dark:bg-slate-700 rounded-xl">
                <FiUser className="text-blue-600 dark:text-blue-400 flex-shrink-0" size={20} />
                <div>
                  <p className="text-xs text-slate-600 dark:text-slate-400">Username</p>
                  <p className="font-semibold text-slate-900 dark:text-white">{user?.username}</p>
                </div>
              </div>

              <div className="flex items-center gap-3 p-4 bg-slate-50 dark:bg-slate-700 rounded-xl">
                <FiMail className="text-purple-600 dark:text-purple-400 flex-shrink-0" size={20} />
                <div>
                  <p className="text-xs text-slate-600 dark:text-slate-400">Email Address</p>
                  <p className="font-semibold text-slate-900 dark:text-white">{user?.email}</p>
                </div>
              </div>

              <div className="flex items-center gap-3 p-4 bg-slate-50 dark:bg-slate-700 rounded-xl">
                <FiAward className="text-pink-600 dark:text-pink-400 flex-shrink-0" size={20} />
                <div>
                  <p className="text-xs text-slate-600 dark:text-slate-400">Channel Status</p>
                  <p className="font-semibold text-slate-900 dark:text-white">
                    {user?.is_creator ? '🎬 Creator' : '👤 Viewer'}
                  </p>
                </div>
              </div>
            </div>

            {user?.bio && (
              <div className="mt-6 p-4 bg-blue-50 dark:bg-blue-900/20 border border-blue-200 dark:border-blue-800 rounded-xl">
                <p className="text-sm text-slate-600 dark:text-slate-400 mb-1">Bio</p>
                <p className="text-slate-900 dark:text-white">{user.bio}</p>
              </div>
            )}
          </div>
        </div>

        {/* Logout Button */}
        <button
          onClick={handleLogout}
          className="w-full py-4 px-6 bg-gradient-to-r from-red-500 to-pink-600 hover:from-red-600 hover:to-pink-700 text-white font-semibold rounded-xl transition-all duration-200 shadow-lg hover:shadow-xl transform hover:-translate-y-0.5 flex items-center justify-center gap-2"
        >
          <FiLogOut size={20} />
          <span>Logout</span>
        </button>

        {/* Additional Info */}
        <div className="mt-8 text-center text-sm text-slate-600 dark:text-slate-400">
          <p>Need help? <a href="#" className="text-blue-600 dark:text-blue-400 hover:underline">Contact support</a></p>
        </div>
      </div>
    </div>
  )
}
