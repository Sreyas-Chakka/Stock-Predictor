'use client'

import { useEffect, useState } from 'react'
import axios from 'axios'
import { UserSettings } from '@/types'
import { formatPercent } from '@/lib/utils'

export default function SettingsPage() {
  const [settings, setSettings] = useState<UserSettings | null>(null)
  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)

  useEffect(() => {
    fetchSettings()
  }, [])

  const fetchSettings = async () => {
    try {
      const { data } = await axios.get('/api/me/settings')
      setSettings(data.settings)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching settings:', error)
      setLoading(false)
    }
  }

  const saveSettings = async (e: React.FormEvent) => {
    e.preventDefault()
    setSaving(true)
    try {
      await axios.put('/api/me/settings', settings)
      alert('Settings saved successfully!')
    } catch (error) {
      console.error('Error saving settings:', error)
      alert('Failed to save settings')
    } finally {
      setSaving(false)
    }
  }

  if (loading || !settings) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-gray-500">Loading settings...</div>
      </div>
    )
  }

  return (
    <div className="px-4 sm:px-0">
      <div className="mb-8">
        <h2 className="text-2xl font-bold text-gray-900">Settings</h2>
        <p className="mt-1 text-sm text-gray-500">
          Customize your prediction and trading parameters
        </p>
      </div>

      <div className="bg-white shadow rounded-lg p-6">
        <form onSubmit={saveSettings} className="space-y-6">
          <div>
            <h3 className="text-lg font-semibold mb-4">Prediction Settings</h3>
            <div>
              <label className="block text-sm font-medium text-gray-700">
                Prediction Threshold
                <span className="ml-2 text-gray-500">
                  (Current: {formatPercent(settings.predictionThreshold)})
                </span>
              </label>
              <input
                type="range"
                min="0.5"
                max="1"
                step="0.01"
                value={settings.predictionThreshold}
                onChange={(e) =>
                  setSettings({ ...settings, predictionThreshold: parseFloat(e.target.value) })
                }
                className="mt-2 block w-full"
              />
              <p className="mt-1 text-sm text-gray-500">
                Minimum confidence level to act on predictions (0.5-1.0)
              </p>
            </div>
          </div>

          <div>
            <h3 className="text-lg font-semibold mb-4">Trading Parameters</h3>
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700">
                  Transaction Cost
                  <span className="ml-2 text-gray-500">
                    (Current: {formatPercent(settings.transactionCost)})
                  </span>
                </label>
                <input
                  type="number"
                  min="0"
                  max="0.1"
                  step="0.0001"
                  value={settings.transactionCost}
                  onChange={(e) =>
                    setSettings({ ...settings, transactionCost: parseFloat(e.target.value) })
                  }
                  className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                />
                <p className="mt-1 text-sm text-gray-500">
                  Commission and fees per trade (as decimal, e.g., 0.001 = 0.1%)
                </p>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700">
                  Slippage
                  <span className="ml-2 text-gray-500">
                    (Current: {formatPercent(settings.slippage)})
                  </span>
                </label>
                <input
                  type="number"
                  min="0"
                  max="0.1"
                  step="0.0001"
                  value={settings.slippage}
                  onChange={(e) =>
                    setSettings({ ...settings, slippage: parseFloat(e.target.value) })
                  }
                  className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                />
                <p className="mt-1 text-sm text-gray-500">
                  Expected price slippage (as decimal, e.g., 0.0005 = 0.05%)
                </p>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700">
                  Stop Loss (Optional)
                  <span className="ml-2 text-gray-500">
                    {settings.stopLoss ? `(Current: ${formatPercent(settings.stopLoss)})` : '(Not set)'}
                  </span>
                </label>
                <input
                  type="number"
                  min="0"
                  max="1"
                  step="0.01"
                  value={settings.stopLoss || ''}
                  onChange={(e) =>
                    setSettings({
                      ...settings,
                      stopLoss: e.target.value ? parseFloat(e.target.value) : undefined,
                    })
                  }
                  className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-primary-500 focus:ring-primary-500"
                  placeholder="Leave empty for no stop loss"
                />
                <p className="mt-1 text-sm text-gray-500">
                  Maximum loss before automatically exiting position (as decimal)
                </p>
              </div>
            </div>
          </div>

          <div className="pt-4">
            <button
              type="submit"
              disabled={saving}
              className="px-6 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700 disabled:bg-gray-400"
            >
              {saving ? 'Saving...' : 'Save Settings'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}
