'use client'

import Link from 'next/link'
import { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import { FiMenu, FiSearch, FiUser, FiBell, FiUpload, FiHome } from 'react-icons/fi'

export default function Navbar() {
  const router = useRouter()
  const [searchQuery, setSearchQuery] = useState('')
  const [isLoggedIn, setIsLoggedIn] = useState(false)
  const [username, setUsername] = useState('')

  // Check if logged in - runs on mount and when route changes
  useEffect(() => {
    const checkAuth = () => {
      const token = localStorage.getItem('access_token')
      const user = localStorage.getItem('user')
      setIsLoggedIn(!!token)
      if (user) {
        try {
          const userData = JSON.parse(user)
          setUsername(userData.username || '')
        } catch (e) {
          console.error('Failed to parse user data')
        }
      }
    }

    checkAuth()
    // Listen for storage changes
    window.addEventListener('storage', checkAuth)
    return () => window.removeEventListener('storage', checkAuth)
  }, [])

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault()
    if (searchQuery.trim()) {
      router.push(`/search?q=${encodeURIComponent(searchQuery)}`)
      setSearchQuery('')
    }
  }

  const handleProfileClick = () => {
    const token = localStorage.getItem('access_token')
    if (token) {
      router.push('/profile')
    } else {
      router.push('/login')
    }
  }

  const handleNotificationsClick = () => {
    const token = localStorage.getItem('access_token')
    if (token) {
      router.push('/notifications')
    } else {
      router.push('/login')
    }
  }

  const handleUploadClick = () => {
    const token = localStorage.getItem('access_token')
    if (token) {
      router.push('/upload')
    } else {
      router.push('/login')
    }
  }

  return (
    <nav className="fixed top-0 w-full bg-white dark:bg-slate-800 border-b border-slate-200 dark:border-slate-700 z-50 backdrop-blur-sm bg-opacity-95 dark:bg-opacity-95">
      <div className="max-w-7xl mx-auto px-4 h-16 flex items-center justify-between">
        {/* Logo */}
        <Link href="/" className="flex items-center gap-2 font-bold text-2xl hover:opacity-80 transition">
          <div className="w-10 h-10 bg-gradient-to-br from-blue-600 to-purple-600 rounded-lg flex items-center justify-center text-white text-lg shadow-lg">
            ▶
          </div>
          <span className="hidden sm:inline bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent font-extrabold">YuTube</span>
        </Link>

        {/* Search */}
        <form onSubmit={handleSearch} className="flex-1 max-w-md mx-4 sm:mx-8">
          <div className="flex items-center border border-slate-300 dark:border-slate-600 rounded-full bg-slate-100 dark:bg-slate-700 hover:border-blue-400 dark:hover:border-blue-500 hover:bg-slate-50 dark:hover:bg-slate-600 transition">
            <input
              type="text"
              placeholder="Search videos..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="flex-1 px-4 py-2.5 bg-transparent outline-none text-sm text-slate-900 dark:text-slate-100 placeholder-slate-500 dark:placeholder-slate-400"
            />
            <button
              type="submit"
              className="px-4 py-2 text-slate-700 dark:text-slate-300 hover:text-blue-600 dark:hover:text-blue-400 transition font-semibold"
              aria-label="Search"
            >
              <FiSearch size={20} />
            </button>
          </div>
        </form>

        {/* Right Icons */}
        <div className="flex items-center gap-1 sm:gap-3">
          {isLoggedIn && (
            <button
              onClick={handleUploadClick}
              className="hidden sm:flex items-center gap-2 px-4 py-2 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white font-semibold rounded-lg transition-all shadow-md hover:shadow-lg transform hover:-translate-y-0.5"
              title="Upload video"
            >
              <FiUpload size={20} />
              <span>Upload</span>
            </button>
          )}

          <button
            onClick={handleNotificationsClick}
            className="p-2.5 text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-700 rounded-full transition-all duration-200"
            title="Notifications"
          >
            <FiBell size={24} />
          </button>

          <button
            onClick={handleProfileClick}
            className="p-2.5 text-slate-700 dark:text-slate-300 hover:bg-gradient-to-r hover:from-blue-100 hover:to-purple-100 dark:hover:from-slate-700 dark:hover:to-slate-600 rounded-full transition-all duration-200"
            title={isLoggedIn ? `Profile (${username})` : 'Login'}
          >
            <FiUser size={24} />
          </button>

          <button
            className="p-2.5 text-slate-700 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-700 rounded-full transition-all duration-200"
            title="Menu"
          >
            <FiMenu size={24} />
          </button>
        </div>
      </div>
    </nav>
  )
}
