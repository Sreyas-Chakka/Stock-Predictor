import { NextRequest, NextResponse } from 'next/server'
import { requireAuth } from '@/lib/auth'
import { prisma } from '@/lib/prisma'
import { z } from 'zod'

const addItemSchema = z.object({
  ticker: z.string().min(1).max(10).toUpperCase(),
})

export async function POST(
  req: NextRequest,
  { params }: { params: { id: string } }
) {
  try {
    const user = await requireAuth()
    const body = await req.json()
    
    const validated = addItemSchema.parse(body)

    // Verify watchlist belongs to user
    const watchlist = await prisma.watchlist.findFirst({
      where: {
        id: params.id,
        userId: user.id,
      },
    })

    if (!watchlist) {
      return NextResponse.json(
        { error: 'Watchlist not found' },
        { status: 404 }
      )
    }

    // Add item (ignore if already exists)
    const item = await prisma.watchlistItem.upsert({
      where: {
        watchlistId_ticker: {
          watchlistId: params.id,
          ticker: validated.ticker,
        },
      },
      update: {},
      create: {
        watchlistId: params.id,
        ticker: validated.ticker,
      },
    })

    return NextResponse.json({ item }, { status: 201 })
  } catch (error) {
    if (error instanceof z.ZodError) {
      return NextResponse.json(
        { error: 'Invalid ticker format', details: error.errors },
        { status: 400 }
      )
    }
    console.error('Error adding watchlist item:', error)
    return NextResponse.json(
      { error: 'Failed to add item' },
      { status: 500 }
    )
  }
}

export async function DELETE(
  req: NextRequest,
  { params }: { params: { id: string } }
) {
  try {
    const user = await requireAuth()
    const { searchParams } = new URL(req.url)
    const ticker = searchParams.get('ticker')

    if (!ticker) {
      return NextResponse.json(
        { error: 'Ticker parameter required' },
        { status: 400 }
      )
    }

    // Verify watchlist belongs to user
    const watchlist = await prisma.watchlist.findFirst({
      where: {
        id: params.id,
        userId: user.id,
      },
    })

    if (!watchlist) {
      return NextResponse.json(
        { error: 'Watchlist not found' },
        { status: 404 }
      )
    }

    await prisma.watchlistItem.delete({
      where: {
        watchlistId_ticker: {
          watchlistId: params.id,
          ticker: ticker.toUpperCase(),
        },
      },
    })

    return NextResponse.json({ success: true })
  } catch (error) {
    console.error('Error removing watchlist item:', error)
    return NextResponse.json(
      { error: 'Failed to remove item' },
      { status: 500 }
    )
  }
}
