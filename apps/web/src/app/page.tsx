import Link from 'next/link'

export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <div className="z-10 max-w-5xl w-full items-center justify-between font-mono text-sm">
        <h1 className="text-4xl font-bold text-center mb-8">
          Stock Predictor
        </h1>
        <p className="text-xl text-center mb-8">
          AI-Powered Trading Platform with Personalized Analytics
        </p>
        
        <div className="flex gap-4 justify-center">
          <Link
            href="/sign-in"
            className="px-6 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition"
          >
            Sign In
          </Link>
          <Link
            href="/sign-up"
            className="px-6 py-3 bg-white text-primary-600 border border-primary-600 rounded-lg hover:bg-primary-50 transition"
          >
            Sign Up
          </Link>
        </div>

        <div className="mt-16 grid grid-cols-1 md:grid-cols-3 gap-8">
          <div className="p-6 border rounded-lg">
            <h3 className="text-lg font-semibold mb-2">🤖 ML Predictions</h3>
            <p className="text-gray-600">
              Advanced machine learning models predict next-day stock movements with confidence scores
            </p>
          </div>
          <div className="p-6 border rounded-lg">
            <h3 className="text-lg font-semibold mb-2">📊 Backtesting</h3>
            <p className="text-gray-600">
              Test your strategies on historical data with comprehensive performance metrics
            </p>
          </div>
          <div className="p-6 border rounded-lg">
            <h3 className="text-lg font-semibold mb-2">🎯 Explainable AI</h3>
            <p className="text-gray-600">
              SHAP values reveal which features drive each prediction for transparency
            </p>
          </div>
        </div>
      </div>
    </main>
  )
}
