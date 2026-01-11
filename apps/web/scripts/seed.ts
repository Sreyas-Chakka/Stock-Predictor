import { PrismaClient } from '@prisma/client'

const prisma = new PrismaClient()

async function main() {
  console.log('Seeding database...')

  // Get the first user (you should have signed in at least once)
  const user = await prisma.user.findFirst()
  
  if (!user) {
    console.error('No user found. Please sign in first to create a user.')
    return
  }

  console.log(`Found user: ${user.email}`)

  // Create a sample watchlist
  let watchlist = await prisma.watchlist.findFirst({
    where: {
      userId: user.id,
      name: 'Tech Stocks',
    },
  })

  if (!watchlist) {
    watchlist = await prisma.watchlist.create({
      data: {
        userId: user.id,
        name: 'Tech Stocks',
        description: 'Popular technology companies',
      },
    })
    console.log(`Created watchlist: ${watchlist.name}`)
  } else {
    console.log(`Watchlist already exists: ${watchlist.name}`)
  }

  // Add some stock tickers
  const tickers = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'NVDA']
  
  for (const ticker of tickers) {
    const existing = await prisma.watchlistItem.findFirst({
      where: {
        watchlistId: watchlist.id,
        ticker,
      },
    })

    if (!existing) {
      await prisma.watchlistItem.create({
        data: {
          watchlistId: watchlist.id,
          ticker,
        },
      })
      console.log(`Added ticker: ${ticker}`)
    } else {
      console.log(`Ticker already exists: ${ticker}`)
    }
  }

  console.log('Seeding complete!')
}

main()
  .catch((e) => {
    console.error(e)
    process.exit(1)
  })
  .finally(async () => {
    await prisma.$disconnect()
  })
