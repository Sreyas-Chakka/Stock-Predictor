# Architecture Documentation

## System Overview

The Stock Predictor platform is a full-stack application consisting of:

1. **Next.js Frontend** - User interface and API gateway
2. **FastAPI ML Service** - Machine learning predictions and backtesting
3. **PostgreSQL Database** - Persistent data storage
4. **Clerk** - Authentication and user management

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend                             │
│                     (Next.js App)                            │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │Dashboard │  │Watchlist │  │ Backtest │  │ Settings │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
│         │              │              │              │       │
│         └──────────────┴──────────────┴──────────────┘       │
│                         │                                     │
│                    ┌────▼─────┐                              │
│                    │ Next.js  │                              │
│                    │   API    │                              │
│                    │  Routes  │                              │
│                    └────┬─────┘                              │
└─────────────────────────┼──────────────────────────────────┘
                          │
                  ┌───────┴────────┐
                  │                │
         ┌────────▼──────┐  ┌──────▼──────────┐
         │   PostgreSQL  │  │  FastAPI ML     │
         │   Database    │  │    Service      │
         │               │  │                 │
         │ ┌───────────┐ │  │ ┌─────────────┐│
         │ │  Users    │ │  │ │Predictions  ││
         │ │Watchlists │ │  │ │Backtesting  ││
         │ │Predictions│ │  │ │  Training   ││
         │ │ Backtests │ │  │ │SHAP/Explain ││
         │ └───────────┘ │  │ └─────────────┘│
         └───────────────┘  └─────────────────┘
                                    │
                            ┌───────▼────────┐
                            │ Market Data    │
                            │   APIs         │
                            │(Yahoo Finance) │
                            └────────────────┘
```

## Data Flow

### 1. User Authentication Flow
```
User → Clerk Sign In → JWT Token → Next.js → Database User Sync → Dashboard
```

### 2. Prediction Flow
```
User Request → Next.js API → FastAPI ML Service
                                    ↓
                            Fetch Market Data
                                    ↓
                            Feature Engineering
                                    ↓
                            Model Prediction
                                    ↓
                            SHAP Explainability
                                    ↓
Next.js API ← Save to Database ← Return Results
     ↓
Dashboard Display
```

### 3. Backtest Flow
```
User Request + Settings → Next.js API → FastAPI ML Service
                                              ↓
                                     Fetch Historical Data
                                              ↓
                                     Train/Load Model
                                              ↓
                                     Generate Predictions
                                              ↓
                                     Run Backtest Engine
                                              ↓
                                     Calculate Metrics
                                              ↓
Next.js API ← Save Results ← Return Performance Data
     ↓
Display Charts & Metrics
```

## Component Details

### Frontend (Next.js)

**Technology Stack:**
- Next.js 14 with App Router
- TypeScript for type safety
- Tailwind CSS for styling
- Clerk for authentication
- Recharts for data visualization
- Axios for API calls

**Key Pages:**
- `/` - Landing page
- `/sign-in` - Authentication
- `/dashboard` - Main dashboard with watchlists and predictions
- `/watchlist` - Manage watchlists
- `/backtest` - Run and view backtests
- `/settings` - User preferences

**API Routes:**
- `/api/watchlists` - CRUD operations for watchlists
- `/api/predictions/latest` - Get latest predictions
- `/api/backtests/run` - Run backtest
- `/api/me/settings` - User settings management

### ML Service (FastAPI)

**Technology Stack:**
- FastAPI for REST API
- SQLAlchemy for database ORM
- scikit-learn for ML models
- SHAP for explainability
- pandas/numpy for data processing
- yfinance for market data

**Key Modules:**

1. **Data Fetcher** (`app/data/fetcher.py`)
   - Fetches OHLCV data from Yahoo Finance
   - Caches data to PostgreSQL
   - Manages data retrieval

2. **Feature Engineering** (`app/features/engineering.py`)
   - Calculates technical indicators
   - Ensures no lookahead bias
   - Features: MA, RSI, MACD, Bollinger Bands, volatility, momentum

3. **ML Models** (`app/ml/models.py`)
   - Logistic Regression (baseline)
   - Gradient Boosting (improved)
   - Walk-forward validation
   - SHAP explainability

4. **Backtesting** (`app/backtest/engine.py`)
   - Strategy simulation
   - Transaction costs & slippage
   - Performance metrics (CAGR, Sharpe, drawdown, win rate)
   - Equity curve generation

**API Endpoints:**
- `POST /predictions/latest` - Generate prediction
- `GET /predictions/history/{ticker}` - Get prediction history
- `POST /backtest/run` - Run backtest
- `POST /data/fetch` - Fetch market data
- `GET /data/cached/{ticker}` - Get cached data

### Database Schema

**Key Tables:**

1. **users** - User accounts (synced from Clerk)
2. **user_settings** - Personalized trading parameters
3. **watchlists** - User watchlists
4. **watchlist_items** - Tickers in watchlists
5. **predictions** - ML predictions
6. **feature_importance** - SHAP values for explainability
7. **backtests** - Backtest results
8. **market_data** - Cached OHLCV data
9. **model_metrics** - Model performance tracking

## Security

1. **Authentication**: Clerk handles all authentication
2. **Authorization**: API routes check user authentication via Clerk
3. **Data Isolation**: All queries filter by userId
4. **CORS**: Configured to allow only frontend origin
5. **Environment Variables**: Sensitive data in .env files

## Scalability Considerations

1. **Caching**: Market data cached in database
2. **Model Storage**: Models saved to disk, can be versioned
3. **Async Processing**: Background jobs for long-running tasks
4. **Database Indexing**: Indexes on ticker, date, userId fields
5. **API Rate Limiting**: Can be added for production

## Testing Strategy

1. **Unit Tests**: Test individual functions (features, models, backtest)
2. **Integration Tests**: Test API endpoints
3. **End-to-End Tests**: Test full user workflows
4. **Coverage Goals**: >80% code coverage

## Deployment

### Development
```bash
# Terminal 1: Start database
docker-compose up postgres

# Terminal 2: Start ML service
cd services/ml
python -m uvicorn app.main:app --reload

# Terminal 3: Start frontend
cd apps/web
npm run dev
```

### Production Considerations
- Use managed PostgreSQL (AWS RDS, Heroku Postgres)
- Deploy ML service to cloud (AWS ECS, Google Cloud Run)
- Deploy frontend to Vercel or similar
- Use environment-specific configs
- Implement monitoring and logging
- Add API rate limiting
- Use CDN for static assets
