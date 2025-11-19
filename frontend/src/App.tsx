import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { Toaster } from 'react-hot-toast'

// Pages
import HomePage from './pages/HomePage'
import CabinListPage from './pages/CabinListPage'
import CabinDetailPage from './pages/CabinDetailPage'
import CabinFormPage from './pages/CabinFormPage'
import AnalyticsPage from './pages/AnalyticsPage'
import TripListPage from './pages/TripListPage'
import TripDetailPage from './pages/TripDetailPage'
import ReviewListPage from './pages/ReviewListPage'

const queryClient = new QueryClient()

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <Router>
        <div className="min-h-screen bg-gray-50">
          <Toaster position="top-right" />
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/cabins" element={<CabinListPage />} />
            <Route path="/cabins/new" element={<CabinFormPage />} />
            <Route path="/cabins/:id" element={<CabinDetailPage />} />
            <Route path="/cabins/:id/edit" element={<CabinFormPage />} />
            <Route path="/analytics" element={<AnalyticsPage />} />
            <Route path="/trips" element={<TripListPage />} />
            <Route path="/trips/:id" element={<TripDetailPage />} />
            <Route path="/reviews" element={<ReviewListPage />} />
          </Routes>
        </div>
      </Router>
    </QueryClientProvider>
  )
}

export default App
