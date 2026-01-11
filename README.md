# Stock Predictor - AI-Powered Trading Platform

A full-stack stock prediction and backtesting platform with personalized user accounts, machine learning predictions, and comprehensive portfolio analytics.

## 🚀 Features

- **User Authentication**: Secure authentication with Clerk
- **Personalized Watchlists**: Create and manage custom stock watchlists
- **ML Predictions**: Next-day direction predictions using gradient boosting models
- **Backtesting Engine**: Test strategies with custom parameters and transaction costs
- **Explainable AI**: SHAP values show which features drive each prediction
- **Advanced Analytics**: CAGR, Sharpe ratio, max drawdown, and win rate metrics
- **Interactive Charts**: Equity curves and performance visualization

## 🏗️ Architecture

```
stock-predictor/
├── apps/
│   └── web/              # Next.js frontend (TypeScript + Tailwind)
├── services/
│   └── ml/               # FastAPI ML service (Python)
├── db/
│   └── migrations/       # Database migrations
└── packages/             # Shared utilities (future)
```

### Tech Stack

**Frontend:**
- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS
- Clerk Authentication
- Recharts for data visualization

**Backend:**
- FastAPI (Python)
- SQLAlchemy ORM
- PostgreSQL database
- Prisma (for Next.js data access)

**ML Pipeline:**
- scikit-learn (Logistic Regression, Gradient Boosting)
- pandas & numpy for data processing
- SHAP for explainability
- Market data from Alpha Vantage/Polygon

## 📋 Prerequisites

- Node.js 18+ and npm
- Python 3.10+
- PostgreSQL 14+
- Clerk account (for authentication)
- Market data API key (Alpha Vantage, Polygon, or Finnhub)

## 🛠️ Setup Instructions

### 1. Clone and Install

```bash
git clone <repository-url>
cd stock-predictor

# Install Node dependencies
npm install

# Install web app dependencies
cd apps/web
npm install
cd ../..

# Install Python dependencies
cd services/ml
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cd ../..
```

### 2. Database Setup

```bash
# Create PostgreSQL database
createdb stock_predictor

# Copy environment file
cp .env.example .env

# Edit .env with your database credentials and API keys

# Run Prisma migrations
npm run db:migrate

# Generate Prisma client
npm run db:generate
```

### 3. Configure Clerk Authentication

1. Sign up at [clerk.com](https://clerk.com)
2. Create a new application
3. Copy your publishable and secret keys to `.env`
4. Configure allowed redirect URLs in Clerk dashboard

### 4. Get Market Data API Key

Choose one provider:
- **Alpha Vantage**: Free tier available at [alphavantage.co](https://www.alphavantage.co)
- **Polygon**: Free tier at [polygon.io](https://polygon.io)
- **Finnhub**: Free tier at [finnhub.io](https://finnhub.io)

Add your API key to `.env`

### 5. Run the Application

```bash
# Start both frontend and ML service
npm run dev

# Or run separately:
# Terminal 1 - Frontend
npm run dev:web

# Terminal 2 - ML Service
npm run dev:ml
```

Access the app at:
- Frontend: http://localhost:3000
- ML API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## 📊 Usage

1. **Sign Up**: Create an account at http://localhost:3000/sign-up
2. **Create Watchlist**: Add tickers you want to track
3. **Configure Settings**: Set your prediction threshold and strategy parameters
4. **View Predictions**: See latest ML predictions with confidence scores
5. **Run Backtests**: Test strategies on historical data with your custom settings
6. **Analyze Results**: Review performance metrics and equity curves

## 🧪 Testing

```bash
# Run all tests
npm test

# Run frontend tests
npm run test:web

# Run ML service tests
npm run test:ml
```

## 📁 Project Structure

```
apps/web/
├── src/
│   ├── app/              # Next.js app router pages
│   │   ├── (auth)/       # Auth pages (sign-in, sign-up)
│   │   ├── dashboard/    # Main dashboard
│   │   ├── watchlist/    # Watchlist management
│   │   ├── backtest/     # Backtest results
│   │   └── api/          # API routes
│   ├── components/       # React components
│   ├── lib/              # Utilities and helpers
│   └── types/            # TypeScript types
├── prisma/
│   └── schema.prisma     # Database schema
└── public/               # Static assets

services/ml/
├── app/
│   ├── main.py           # FastAPI app
│   ├── routers/          # API endpoints
│   ├── models/           # ML models
│   ├── features/         # Feature engineering
│   ├── backtest/         # Backtesting engine
│   └── data/             # Data fetching
├── tests/                # Unit tests
└── requirements.txt      # Python dependencies
```

## 🔑 Environment Variables

See `.env.example` for all required environment variables.

### Clerk (Authentication)

For local development, configure Clerk keys for the web app:

```bash
cd apps/web
cp .env.local.example .env.local
# Edit .env.local and set:
# NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=pk_test_...
# CLERK_SECRET_KEY=sk_test_...
```

If these keys are missing in development, the app will run with auth disabled (sign-in/sign-up pages will show a helpful message, and protected UI elements are hidden).

## 📸 Screenshots

[Placeholder for Dashboard Screenshot]

[Placeholder for Watchlist Screenshot]

[Placeholder for Backtest Results Screenshot]

[Placeholder for Predictions with SHAP Screenshot]

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License - see LICENSE file for details

## ⚠️ Disclaimer

This application is for educational purposes only. Stock predictions are not financial advice. Always do your own research and consult with a financial advisor before making investment decisions.
