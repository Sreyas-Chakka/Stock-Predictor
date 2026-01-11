'use client'

import { useEffect, useState } from 'react'
import axios from 'axios'
import { Watchlist } from '@/types'

export default function WatchlistPage() {
  const [watchlists, setWatchlists] = useState<Watchlist[]>([])
  const [loading, setLoading] = useState(true)
  const [showCreateForm, setShowCreateForm] = useState(false)
  const [newWatchlistName, setNewWatchlistName] = useState('')
  const [newWatchlistDesc, setNewWatchlistDesc] = useState('')
  const [selectedWatchlist, setSelectedWatchlist] = useState<string | null>(null)
  const [newTicker, setNewTicker] = useState('')

  useEffect(() => {
    fetchWatchlists()
  }, [])

  const fetchWatchlists = async () => {
    try {
      const { data } = await axios.get('/api/watchlists')
      setWatchlists(data.watchlists)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching watchlists:', error)
      setLoading(false)
    }
  }

  const createWatchlist = async (e: React.FormEvent) => {
    e.preventDefault()
    try {
      await axios.post('/api/watchlists', {
        name: newWatchlistName,
        description: newWatchlistDesc,
      })
      setNewWatchlistName('')
      setNewWatchlistDesc('')
      setShowCreateForm(false)
      fetchWatchlists()
    } catch (error) {
      console.error('Error creating watchlist:', error)
      alert('Failed to create watchlist')
    }
  }

  const addTicker = async (watchlistId: string) => {
    if (!newTicker) return
    try {
      await axios.post(`/api/watchlists/${watchlistId}/items`, {
        ticker: newTicker.toUpperCase(),
      })
      setNewTicker('')
      setSelectedWatchlist(null)
      fetchWatchlists()
    } catch (error) {
      console.error('Error adding ticker:', error)
      alert('Failed to add ticker')
    }
  }

  const removeTicker = async (watchlistId: string, ticker: string) => {
    if (!confirm(`Remove ${ticker} from watchlist?`)) return
    try {
      await axios.delete(`/api/watchlists/${watchlistId}/items?ticker=${ticker}`)
      fetchWatchlists()
    } catch (error) {
      console.error('Error removing ticker:', error)
      alert('Failed to remove ticker')
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-gray-500">Loading watchlists...</div>
      </div>
    )
  }

  return (
    <div className="px-4 sm:px-0">
      <div className="mb-8 flex justify-between items-center">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Watchlists</h2>
          <p className="mt-1 text-sm text-gray-500">
            Manage your stock watchlists
          </p>
        </div>
        <button
          onClick={() => setShowCreateForm(true)}
          className="px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
        >
          Create Watchlist
        </button>
      </div>

      {showCreateForm && (
        <div className="mb-6 bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold mb-4">Create New Watchlist</h3>
          <form onSubmit={createWatchlist} className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700">Name</label>
              <input
                type="text"
                value={newWatchlistName}
                onChange={(e) => setNewWatchlistName(e.target.value)}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                required
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">Description (optional)</label>
              <textarea
                value={newWatchlistDesc}
                onChange={(e) => setNewWatchlistDesc(e.target.value)}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                rows={3}
              />
            </div>
            <div className="flex gap-2">
              <button
                type="submit"
                className="px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
              >
                Create
              </button>
              <button
                type="button"
                onClick={() => setShowCreateForm(false)}
                className="px-4 py-2 bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300"
              >
                Cancel
              </button>
            </div>
          </form>
        </div>
      )}

      <div className="space-y-4">
        {watchlists.map((watchlist) => (
          <div key={watchlist.id} className="bg-white shadow rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b">
              <h3 className="text-lg font-semibold">{watchlist.name}</h3>
              {watchlist.description && (
                <p className="text-sm text-gray-500">{watchlist.description}</p>
              )}
            </div>
            <div className="p-6">
              <div className="flex flex-wrap gap-2 mb-4">
                {watchlist.items.map((item) => (
                  <div
                    key={item.id}
                    className="inline-flex items-center gap-2 px-3 py-1 bg-primary-50 text-primary-700 rounded-full"
                  >
                    <span className="font-medium">{item.ticker}</span>
                    <button
                      onClick={() => removeTicker(watchlist.id, item.ticker)}
                      className="text-primary-400 hover:text-primary-600"
                    >
                      ×
                    </button>
                  </div>
                ))}
              </div>
              {selectedWatchlist === watchlist.id ? (
                <div className="flex gap-2">
                  <input
                    type="text"
                    value={newTicker}
                    onChange={(e) => setNewTicker(e.target.value.toUpperCase())}
                    placeholder="Ticker (e.g., AAPL)"
                    className="flex-1 rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                  />
                  <button
                    onClick={() => addTicker(watchlist.id)}
                    className="px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
                  >
                    Add
                  </button>
                  <button
                    onClick={() => {
                      setSelectedWatchlist(null)
                      setNewTicker('')
                    }}
                    className="px-4 py-2 bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300"
                  >
                    Cancel
                  </button>
                </div>
              ) : (
                <button
                  onClick={() => setSelectedWatchlist(watchlist.id)}
                  className="text-sm text-primary-600 hover:text-primary-700"
                >
                  + Add Ticker
                </button>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
