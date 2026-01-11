import { NextRequest, NextResponse } from 'next/server'
import { requireAuth } from '@/lib/auth'
import { prisma } from '@/lib/prisma'
import { z } from 'zod'

const updateSettingsSchema = z.object({
  predictionThreshold: z.number().min(0.5).max(1).optional(),
  transactionCost: z.number().min(0).max(0.1).optional(),
  slippage: z.number().min(0).max(0.1).optional(),
  stopLoss: z.number().min(0).max(1).nullable().optional(),
})

export async function GET(req: NextRequest) {
  try {
    const user = await requireAuth()

    const settings = await prisma.userSettings.findUnique({
      where: { userId: user.id },
    })

    if (!settings) {
      return NextResponse.json(
        { error: 'Settings not found' },
        { status: 404 }
      )
    }

    return NextResponse.json({ settings })
  } catch (error) {
    console.error('Error fetching settings:', error)
    return NextResponse.json(
      { error: 'Failed to fetch settings' },
      { status: 500 }
    )
  }
}

export async function PUT(req: NextRequest) {
  try {
    const user = await requireAuth()
    const body = await req.json()
    
    const validated = updateSettingsSchema.parse(body)

    const settings = await prisma.userSettings.update({
      where: { userId: user.id },
      data: validated,
    })

    return NextResponse.json({ settings })
  } catch (error) {
    if (error instanceof z.ZodError) {
      return NextResponse.json(
        { error: 'Invalid settings data', details: error.errors },
        { status: 400 }
      )
    }
    console.error('Error updating settings:', error)
    return NextResponse.json(
      { error: 'Failed to update settings' },
      { status: 500 }
    )
  }
}
