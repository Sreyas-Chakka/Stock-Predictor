import { NextRequest, NextResponse } from 'next/server'
import { requireAuth } from '@/lib/auth'
import { prisma } from '@/lib/prisma'

export async function GET(req: NextRequest) {
  try {
    await requireAuth()
    
    const { searchParams } = new URL(req.url)
    const ticker = searchParams.get('ticker')

    if (!ticker) {
      return NextResponse.json(
        { error: 'Ticker parameter required' },
        { status: 400 }
      )
    }

    const prediction = await prisma.prediction.findFirst({
      where: { ticker: ticker.toUpperCase() },
      orderBy: { predictionDate: 'desc' },
    })

    if (!prediction) {
      return NextResponse.json(
        { error: 'No prediction found for ticker' },
        { status: 404 }
      )
    }

    // Get feature importance
    const featureImportance = await prisma.featureImportance.findMany({
      where: {
        ticker: ticker.toUpperCase(),
        predictionDate: prediction.predictionDate,
      },
      orderBy: { importance: 'desc' },
      take: 5,
    })

    return NextResponse.json({
      prediction,
      featureImportance,
    })
  } catch (error) {
    console.error('Error fetching prediction:', error)
    return NextResponse.json(
      { error: 'Failed to fetch prediction' },
      { status: 500 }
    )
  }
}
