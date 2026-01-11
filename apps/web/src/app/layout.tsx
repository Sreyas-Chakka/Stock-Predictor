import { ClerkProvider } from '@clerk/nextjs'
import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ subsets: ['latin'] })

export const metadata = {
  title: 'Stock Predictor - AI-Powered Trading Platform',
  description: 'Predict stock movements with machine learning and backtest your strategies',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  const publishableKey = process.env.NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY
  return (
    publishableKey ? (
      <ClerkProvider publishableKey={publishableKey}>
        <html lang="en">
          <body className={inter.className}>{children}</body>
        </html>
      </ClerkProvider>
    ) : (
      <html lang="en">
        <body className={inter.className}>{children}</body>
      </html>
    )
  )
}
