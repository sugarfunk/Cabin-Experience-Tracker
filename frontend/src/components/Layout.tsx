import { Link, useLocation } from 'react-router-dom'
import { ReactNode } from 'react'

interface LayoutProps {
  children: ReactNode
}

export default function Layout({ children }: LayoutProps) {
  const location = useLocation()

  const isActive = (path: string) => {
    return location.pathname === path || location.pathname.startsWith(path + '/')
  }

  const navLinkClass = (path: string) => {
    const base = 'px-3 py-2 rounded-md text-sm font-medium transition-colors'
    return isActive(path)
      ? `${base} bg-green-700 text-white`
      : `${base} text-green-100 hover:bg-green-600 hover:text-white`
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navigation */}
      <nav className="bg-green-800 shadow-lg">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex">
              <Link to="/" className="flex items-center">
                <span className="text-white text-xl font-bold">
                  Mountain Cabin Tracker
                </span>
              </Link>
              <div className="hidden sm:ml-8 sm:flex sm:space-x-4">
                <Link to="/cabins" className={navLinkClass('/cabins')}>
                  Cabins
                </Link>
                <Link to="/trips" className={navLinkClass('/trips')}>
                  Trips
                </Link>
                <Link to="/reviews" className={navLinkClass('/reviews')}>
                  Reviews
                </Link>
                <Link to="/analytics" className={navLinkClass('/analytics')}>
                  Analytics
                </Link>
              </div>
            </div>
            <div className="flex items-center">
              <Link
                to="/cabins/new"
                className="ml-4 px-4 py-2 bg-white text-green-800 rounded-md text-sm font-medium hover:bg-green-50 transition-colors"
              >
                + New Cabin
              </Link>
            </div>
          </div>
        </div>

        {/* Mobile menu */}
        <div className="sm:hidden">
          <div className="px-2 pt-2 pb-3 space-y-1">
            <Link
              to="/cabins"
              className={`${navLinkClass('/cabins')} block`}
            >
              Cabins
            </Link>
            <Link
              to="/trips"
              className={`${navLinkClass('/trips')} block`}
            >
              Trips
            </Link>
            <Link
              to="/reviews"
              className={`${navLinkClass('/reviews')} block`}
            >
              Reviews
            </Link>
            <Link
              to="/analytics"
              className={`${navLinkClass('/analytics')} block`}
            >
              Analytics
            </Link>
          </div>
        </div>
      </nav>

      {/* Main content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {children}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
          <p className="text-center text-gray-500 text-sm">
            Mountain Cabin Review System - Track your mountain adventures
          </p>
        </div>
      </footer>
    </div>
  )
}
