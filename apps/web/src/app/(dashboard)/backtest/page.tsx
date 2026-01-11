'use client'

import { useEffect, useState } from 'react'
import { useSearchParams } from 'next/navigation'
import axios from 'axios'
import { Backtest } from '@/types'
import { formatCurrency, formatPercent, formatDate } from '@/lib/utils'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'

export default function BacktestPage() {
  const searchParams = useSearchParams()
  const tickerParam = searchParams.get('ticker')
  
  const [ticker, setTicker] = useState(tickerParam || '')
  const [startDate, setStartDate] = useState('2023-01-01')
  const [endDate, setEndDate] = useState('2024-01-01')
  const [backtests, setBacktests] = useState<Backtest[]>([])
  const [currentBacktest, setCurrentBacktest] = useState<Backtest | null>(null)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    fetchBacktests()
  }, [])

  const fetchBacktests = async () => {
    try {
      const url = ticker ? `/api/backtests/run?ticker=${ticker}` : '/api/backtests/run'
      const { data } = await axios.get(url)
      setBacktests(data.backtests)
    } catch (error) {
      console.error('Error fetching backtests:', error)
    }
  }

  const runBacktest = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    try {
      const { data } = await axios.post('/api/backtests/run', {
        ticker: ticker.toUpperCase(),
        startDate,
        endDate,
      })
      setCurrentBacktest(data.backtest)
      fetchBacktests()
    } catch (error) {
      console.error('Error running backtest:', error)
      alert('Failed to run backtest')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="px-4 sm:px-0">
      <div className="mb-8">
        <h2 className="text-2xl font-bold text-gray-900">Backtest</h2>
        <p className="mt-1 text-sm text-gray-500">
          Test your trading strategy on historical data
        </p>
      </div>

      <div className="bg-white shadow rounded-lg p-6 mb-6">
        <h3 className="text-lg font-semibold mb-4">Run New Backtest</h3>
        <form onSubmit={runBacktest} className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700">Ticker</label>
              <input
                type="text"
                value={ticker}
                onChange={(e) => setTicker(e.target.value.toUpperCase())}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                required
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">Start Date</label>
              <input
                type="date"
                value={startDate}
                onChange={(e) => setStartDate(e.target.value)}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                required
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">End Date</label>
              <input
                type="date"
                value={endDate}
                onChange={(e) => setEndDate(e.target.value)}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                required
              />
            </div>
          </div>
          <button
            type="submit"
            disabled={loading}
            className="px-6 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700 disabled:bg-gray-400"
          >
            {loading ? 'Running...' : 'Run Backtest'}
          </button>
        </form>
      </div>

      {currentBacktest && (
        <div className="bg-white shadow rounded-lg p-6 mb-6">
          <h3 className="text-lg font-semibold mb-4">Latest Results: {currentBacktest.ticker}</h3>
          
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
            <div className="bg-gray-50 p-4 rounded-lg">
              <div className="text-sm text-gray-500">Total Return</div>
              <div className={`text-2xl font-bold ${currentBacktest.totalReturn >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                {formatPercent(currentBacktest.totalReturn)}
              </div>
            </div>
            <div className="bg-gray-50 p-4 rounded-lg">
              <div className="text-sm text-gray-500">CAGR</div>
              <div className={`text-2xl font-bold ${currentBacktest.cagr >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                {formatPercent(currentBacktest.cagr)}
              </div>
            </div>
            <div className="bg-gray-50 p-4 rounded-lg">
              <div className="text-sm text-gray-500">Sharpe Ratio</div>
              <div className="text-2xl font-bold text-gray-900">
                {currentBacktest.sharpeRatio.toFixed(2)}
              </div>
            </div>
            <div className="bg-gray-50 p-4 rounded-lg">
              <div className="text-sm text-gray-500">Max Drawdown</div>
              <div className="text-2xl font-bold text-red-600">
                {formatPercent(currentBacktest.maxDrawdown)}
              </div>
            </div>
            <div className="bg-gray-50 p-4 rounded-lg">
              <div className="text-sm text-gray-500">Win Rate</div>
              <div className="text-2xl font-bold text-gray-900">
                {formatPercent(currentBacktest.winRate)}
              </div>
            </div>
            <div className="bg-gray-50 p-4 rounded-lg">
              <div className="text-sm text-gray-500">Total Trades</div>
              <div className="text-2xl font-bold text-gray-900">
                {currentBacktest.totalTrades}
              </div>
            </div>
            <div className="bg-gray-50 p-4 rounded-lg">
              <div className="text-sm text-gray-500">Initial Capital</div>
              <div className="text-2xl font-bold text-gray-900">
                {formatCurrency(currentBacktest.initialCapital)}
              </div>
            </div>
            <div className="bg-gray-50 p-4 rounded-lg">
              <div className="text-sm text-gray-500">Final Capital</div>
              <div className="text-2xl font-bold text-gray-900">
                {formatCurrency(currentBacktest.finalCapital)}
              </div>
            </div>
          </div>

          <div className="mt-6">
            <h4 className="text-md font-semibold mb-4">Equity Curve</h4>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={currentBacktest.equityCurve}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" />
                <YAxis />
                <Tooltip formatter={(value: number) => formatCurrency(value)} />
                <Line type="monotone" dataKey="equity" stroke="#0ea5e9" strokeWidth={2} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      )}

      <div className="bg-white shadow rounded-lg overflow-hidden">
        <div className="px-6 py-4 border-b">
          <h3 className="text-lg font-semibold">Previous Backtests</h3>
        </div>
        <div className="divide-y">
          {backtests.map((backtest) => (
            <div
              key={backtest.id}
              className="px-6 py-4 hover:bg-gray-50 cursor-pointer"
              onClick={() => setCurrentBacktest(backtest)}
            >
              <div className="flex justify-between items-center">
                <div>
                  <h4 className="font-semibold">{backtest.ticker}</h4>
                  <p className="text-sm text-gray-500">
                    {formatDate(backtest.startDate)} - {formatDate(backtest.endDate)}
                  </p>
                </div>
                <div className="text-right">
                  <div className={`font-semibold ${backtest.totalReturn >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                    {formatPercent(backtest.totalReturn)}
                  </div>
                  <div className="text-sm text-gray-500">
                    Sharpe: {backtest.sharpeRatio.toFixed(2)}
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
