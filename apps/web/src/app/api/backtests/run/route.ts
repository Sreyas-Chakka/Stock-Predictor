import { NextRequest, NextResponse } from 'next/server'
import { requireAuth } from '@/lib/auth'
import { prisma } from '@/lib/prisma'
import { z } from 'zod'
import axios from 'axios'

const backtestSchema = z.object({
  ticker: z.string().min(1).max(10).toUpperCase(),
  startDate: z.string(),
  endDate: z.string(),
  initialCapital: z.number().optional().default(10000),
})

export async function POST(req: NextRequest) {
  try {
    const user = await requireAuth()
    const body = await req.json()
    
    const validated = backtestSchema.parse(body)

    // Get user settings
    const settings = await user.settings

    if (!settings) {
      return NextResponse.json(
        { error: 'User settings not found' },
        { status: 400 }
      )
    }

    // Call ML service to run backtest
    const mlApiUrl = process.env.NEXT_PUBLIC_ML_API_URL || 'http://localhost:8000'
    const response = await axios.post(`${mlApiUrl}/backtest/run`, {
      ticker: validated.ticker,
      start_date: validated.startDate,
      end_date: validated.endDate,
      initial_capital: validated.initialCapital,
      prediction_threshold: settings.predictionThreshold,
      transaction_cost: settings.transactionCost,
      slippage: settings.slippage,
      stop_loss: settings.stopLoss,
    })

    const backtestData = response.data

    // Save backtest results to database
    const backtest = await prisma.backtest.create({
      data: {
        userId: user.id,
        ticker: validated.ticker,
        startDate: new Date(validated.startDate),
        endDate: new Date(validated.endDate),
        initialCapital: validated.initialCapital,
        predictionThreshold: settings.predictionThreshold,
        transactionCost: settings.transactionCost,
        slippage: settings.slippage,
        stopLoss: settings.stopLoss,
        finalCapital: backtestData.final_capital,
        totalReturn: backtestData.total_return,
        cagr: backtestData.cagr,
        sharpeRatio: backtestData.sharpe_ratio,
        maxDrawdown: backtestData.max_drawdown,
        winRate: backtestData.win_rate,
        totalTrades: backtestData.total_trades,
        equityCurve: backtestData.equity_curve,
        modelType: backtestData.model_type,
        modelVersion: backtestData.model_version,
      },
    })

    return NextResponse.json({ backtest }, { status: 201 })
  } catch (error) {
    if (error instanceof z.ZodError) {
      return NextResponse.json(
        { error: 'Invalid request data', details: error.errors },
        { status: 400 }
      )
    }
    if (axios.isAxiosError(error)) {
      return NextResponse.json(
        { error: 'ML service error', details: error.response?.data },
        { status: error.response?.status || 500 }
      )
    }
    console.error('Error running backtest:', error)
    return NextResponse.json(
      { error: 'Failed to run backtest' },
      { status: 500 }
    )
  }
}

export async function GET(req: NextRequest) {
  try {
    const user = await requireAuth()
    const { searchParams } = new URL(req.url)
    const ticker = searchParams.get('ticker')

    const where = ticker
      ? { userId: user.id, ticker: ticker.toUpperCase() }
      : { userId: user.id }

    const backtests = await prisma.backtest.findMany({
      where,
      orderBy: { createdAt: 'desc' },
      take: 10,
    })

    return NextResponse.json({ backtests })
  } catch (error) {
    console.error('Error fetching backtests:', error)
    return NextResponse.json(
      { error: 'Failed to fetch backtests' },
      { status: 500 }
    )
  }
}
