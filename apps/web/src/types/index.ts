export interface Prediction {
  id: string
  ticker: string
  predictionDate: Date
  targetDate: Date
  probabilityUp: number
  probabilityDown: number
  predictedDirection: 'UP' | 'DOWN'
  confidence: 'LOW' | 'MEDIUM' | 'HIGH'
  modelType: string
  modelVersion: string
  features?: Record<string, number>
}

export interface FeatureImportance {
  featureName: string
  importance: number
  shapValue: number
}

export interface Backtest {
  id: string
  ticker: string
  startDate: Date
  endDate: Date
  initialCapital: number
  finalCapital: number
  totalReturn: number
  cagr: number
  sharpeRatio: number
  maxDrawdown: number
  winRate: number
  totalTrades: number
  equityCurve: Array<{ date: string; equity: number }>
  modelType: string
  modelVersion: string
  createdAt: Date
}

export interface Watchlist {
  id: string
  name: string
  description?: string
  items: WatchlistItem[]
  createdAt: Date
  updatedAt: Date
}

export interface WatchlistItem {
  id: string
  ticker: string
  addedAt: Date
}

export interface UserSettings {
  predictionThreshold: number
  transactionCost: number
  slippage: number
  stopLoss?: number
}

export interface BacktestRequest {
  ticker: string
  startDate: string
  endDate: string
  initialCapital?: number
}

export interface PredictionRequest {
  ticker: string
}
