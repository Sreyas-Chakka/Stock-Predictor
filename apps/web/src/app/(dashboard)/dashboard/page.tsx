'use client'

import { useEffect, useState } from 'react'
import axios from 'axios'
import { Watchlist, Prediction, FeatureImportance } from '@/types'
import { formatPercent } from '@/lib/utils'
import Link from 'next/link'

export default function DashboardPage() {
  const [watchlists, setWatchlists] = useState<Watchlist[]>([])
  const [predictions, setPredictions] = useState<Record<string, { prediction: Prediction; features: FeatureImportance[] }>>({})
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchData()
  }, [])

  const fetchData = async () => {
    try {
      // Sync user on first load
      await axios.post('/api/webhooks/user')
      
      // Fetch watchlists
      const { data: watchlistData } = await axios.get('/api/watchlists')
      setWatchlists(watchlistData.watchlists)

      // Fetch predictions for all tickers
      const tickers = new Set<string>()
      watchlistData.watchlists.forEach((wl: Watchlist) => {
        wl.items.forEach(item => tickers.add(item.ticker))
      })

      const predictionPromises = Array.from(tickers).map(async ticker => {
        try {
          const { data } = await axios.get(`/api/predictions/latest?ticker=${ticker}`)
          return { ticker, data }
        } catch (error) {
          return { ticker, data: null }
        }
      })

      const predictionResults = await Promise.all(predictionPromises)
      const predictionsMap: Record<string, any> = {}
      predictionResults.forEach(({ ticker, data }) => {
        if (data) {
          predictionsMap[ticker] = data
        }
      })
      setPredictions(predictionsMap)

      setLoading(false)
    } catch (error) {
      console.error('Error fetching data:', error)
      setLoading(false)
    }
  }

  const getConfidenceColor = (confidence: string) => {
    switch (confidence) {
      case 'HIGH':
        return 'text-green-600 bg-green-50'
      case 'MEDIUM':
        return 'text-yellow-600 bg-yellow-50'
      case 'LOW':
        return 'text-red-600 bg-red-50'
      default:
        return 'text-gray-600 bg-gray-50'
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-gray-500">Loading dashboard...</div>
      </div>
    )
  }

  return (
    <div className="px-4 sm:px-0">
      <div className="mb-8">
        <h2 className="text-2xl font-bold text-gray-900">Dashboard</h2>
        <p className="mt-1 text-sm text-gray-500">
          Overview of your watchlists and latest predictions
        </p>
      </div>

      {watchlists.length === 0 ? (
        <div className="text-center py-12">
          <h3 className="mt-2 text-sm font-semibold text-gray-900">No watchlists</h3>
          <p className="mt-1 text-sm text-gray-500">Get started by creating a watchlist.</p>
          <div className="mt-6">
            <Link
              href="/watchlist"
              className="inline-flex items-center px-4 py-2 border border-transparent shadow-sm text-sm font-medium rounded-md text-white bg-primary-600 hover:bg-primary-700"
            >
              Create Watchlist
            </Link>
          </div>
        </div>
      ) : (
        <div className="space-y-6">
          {watchlists.map((watchlist) => (
            <div key={watchlist.id} className="bg-white shadow rounded-lg overflow-hidden">
              <div className="px-6 py-4 border-b border-gray-200">
                <h3 className="text-lg font-semibold text-gray-900">{watchlist.name}</h3>
                {watchlist.description && (
                  <p className="text-sm text-gray-500">{watchlist.description}</p>
                )}
              </div>
              <div className="divide-y divide-gray-200">
                {watchlist.items.map((item) => {
                  const predictionData = predictions[item.ticker]
                  const prediction = predictionData?.prediction
                  const features = predictionData?.featureImportance || []

                  return (
                    <div key={item.id} className="px-6 py-4 hover:bg-gray-50">
                      <div className="flex items-center justify-between">
                        <div className="flex-1">
                          <h4 className="text-lg font-bold text-gray-900">{item.ticker}</h4>
                          {prediction ? (
                            <div className="mt-2 space-y-2">
                              <div className="flex items-center gap-4">
                                <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getConfidenceColor(prediction.confidence)}`}>
                                  {prediction.confidence} Confidence
                                </span>
                                <span className={`text-sm font-semibold ${prediction.predictedDirection === 'UP' ? 'text-green-600' : 'text-red-600'}`}>
                                  {prediction.predictedDirection} {formatPercent(prediction.predictedDirection === 'UP' ? prediction.probabilityUp : prediction.probabilityDown)}
                                </span>
                              </div>
                              {features.length > 0 && (
                                <div className="text-xs text-gray-500">
                                  <span className="font-medium">Top factors:</span>{' '}
                                  {features.slice(0, 3).map(f => f.featureName).join(', ')}
                                </div>
                              )}
                            </div>
                          ) : (
                            <p className="mt-1 text-sm text-gray-500">No prediction available</p>
                          )}
                        </div>
                        <Link
                          href={`/backtest?ticker=${item.ticker}`}
                          className="ml-4 px-4 py-2 border border-primary-600 text-primary-600 rounded-md text-sm font-medium hover:bg-primary-50"
                        >
                          Run Backtest
                        </Link>
                      </div>
                    </div>
                  )
                })}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
