# Complete Project Structure

```
stock-predictor/
│
├── apps/
│   └── web/                                    # Next.js Frontend Application
│       ├── src/
│       │   ├── app/
│       │   │   ├── (auth)/                    # Authentication Routes
│       │   │   │   ├── sign-in/
│       │   │   │   │   └── [[...sign-in]]/
│       │   │   │   │       └── page.tsx
│       │   │   │   └── sign-up/
│       │   │   │       └── [[...sign-up]]/
│       │   │   │           └── page.tsx
│       │   │   │
│       │   │   ├── (dashboard)/               # Protected Dashboard Routes
│       │   │   │   ├── layout.tsx             # Dashboard layout with nav
│       │   │   │   ├── dashboard/
│       │   │   │   │   └── page.tsx          # Main dashboard
│       │   │   │   ├── watchlist/
│       │   │   │   │   └── page.tsx          # Watchlist management
│       │   │   │   ├── backtest/
│       │   │   │   │   └── page.tsx          # Backtest results
│       │   │   │   └── settings/
│       │   │   │       └── page.tsx          # User settings
│       │   │   │
│       │   │   ├── api/                       # API Routes
│       │   │   │   ├── webhooks/
│       │   │   │   │   └── user/
│       │   │   │   │       └── route.ts      # User sync webhook
│       │   │   │   ├── watchlists/
│       │   │   │   │   ├── route.ts          # List/create watchlists
│       │   │   │   │   └── [id]/
│       │   │   │   │       └── items/
│       │   │   │   │           └── route.ts  # Add/remove items
│       │   │   │   ├── predictions/
│       │   │   │   │   └── latest/
│       │   │   │   │       └── route.ts      # Get predictions
│       │   │   │   ├── backtests/
│       │   │   │   │   └── run/
│       │   │   │   │       └── route.ts      # Run backtest
│       │   │   │   └── me/
│       │   │   │       └── settings/
│       │   │   │           └── route.ts      # User settings
│       │   │   │
│       │   │   ├── layout.tsx                 # Root layout
│       │   │   ├── page.tsx                   # Landing page
│       │   │   └── globals.css                # Global styles
│       │   │
│       │   ├── components/                    # Reusable React Components
│       │   │   └── (component files here)
│       │   │
│       │   ├── lib/                           # Utility Libraries
│       │   │   ├── prisma.ts                 # Prisma client
│       │   │   ├── auth.ts                   # Auth helpers
│       │   │   └── utils.ts                  # Utility functions
│       │   │
│       │   ├── types/                         # TypeScript Type Definitions
│       │   │   └── index.ts                  # Main types
│       │   │
│       │   ├── __tests__/                     # Frontend Tests
│       │   │   └── utils.test.ts             # Utility tests
│       │   │
│       │   └── middleware.ts                  # Clerk middleware
│       │
│       ├── prisma/
│       │   └── schema.prisma                  # Database Schema
│       │
│       ├── public/                            # Static Assets
│       │
│       ├── package.json                       # Frontend dependencies
│       ├── tsconfig.json                      # TypeScript config
│       ├── next.config.js                     # Next.js config
│       ├── tailwind.config.ts                 # Tailwind config
│       ├── postcss.config.js                  # PostCSS config
│       ├── jest.config.js                     # Jest config
│       └── jest.setup.js                      # Jest setup
│
├── services/
│   └── ml/                                    # FastAPI ML Service
│       ├── app/
│       │   ├── routers/                      # API Route Handlers
│       │   │   ├── __init__.py
│       │   │   ├── predictions.py            # Prediction endpoints
│       │   │   ├── backtest.py               # Backtest endpoints
│       │   │   └── data.py                   # Data endpoints
│       │   │
│       │   ├── models/                        # Data Models
│       │   │   ├── __init__.py
│       │   │   ├── db_models.py              # SQLAlchemy models
│       │   │   └── schemas.py                # Pydantic schemas
│       │   │
│       │   ├── data/                          # Data Management
│       │   │   ├── __init__.py
│       │   │   └── fetcher.py                # Market data fetching
│       │   │
│       │   ├── features/                      # Feature Engineering
│       │   │   ├── __init__.py
│       │   │   └── engineering.py            # Technical indicators
│       │   │
│       │   ├── ml/                            # Machine Learning
│       │   │   ├── __init__.py
│       │   │   └── models.py                 # ML models & training
│       │   │
│       │   ├── backtest/                      # Backtesting Engine
│       │   │   ├── __init__.py
│       │   │   └── engine.py                 # Backtest logic
│       │   │
│       │   ├── __init__.py
│       │   ├── main.py                        # FastAPI app
│       │   ├── config.py                      # Configuration
│       │   └── database.py                    # Database setup
│       │
│       ├── tests/                             # ML Service Tests
│       │   ├── __init__.py
│       │   ├── test_features.py              # Feature tests
│       │   ├── test_backtest.py              # Backtest tests
│       │   └── test_models.py                # Model tests
│       │
│       ├── requirements.txt                   # Python dependencies
│       └── pytest.ini                         # Pytest config
│
├── screenshots/                               # Application Screenshots
│   └── (screenshot files)
│
├── .env.example                               # Environment template
├── .gitignore                                 # Git ignore rules
├── package.json                               # Root package file
├── docker-compose.yml                         # Database services
├── setup.sh                                   # Setup automation
│
├── README.md                                  # Main documentation
├── ARCHITECTURE.md                            # Architecture docs
├── API.md                                     # API documentation
├── DEVELOPMENT.md                             # Development guide
├── PROJECT_SUMMARY.md                         # Project summary
└── SCREENSHOTS.md                             # Screenshot guide
```

## File Count Summary

### Frontend (apps/web/)
- **Pages**: 6 (landing, sign-in, sign-up, dashboard, watchlist, backtest, settings)
- **API Routes**: 6 route files
- **Components**: Modular structure (ready for expansion)
- **Lib/Utils**: 3 utility files
- **Config Files**: 7
- **Tests**: 1 test file (expandable)

### ML Service (services/ml/)
- **Routers**: 3 router files
- **Models**: 2 model files
- **Data**: 1 fetcher file
- **Features**: 1 engineering file
- **ML**: 1 model file
- **Backtest**: 1 engine file
- **Tests**: 3 test files
- **Config**: 3 files (main, config, database)

### Documentation
- **Guides**: 5 comprehensive documents
- **Config**: Docker, environment, setup script

### Total
- **~70+ files** created
- **~8,000+ lines of code**
- **Full-stack application** ready for development

## Key Directories

### Data Flow Directories
```
Market Data → data/fetcher.py → Database (market_data table)
                ↓
        features/engineering.py → ML ready features
                ↓
            ml/models.py → Predictions
                ↓
        Database (predictions table) → API → Frontend
```

### User Request Flow
```
Frontend Page → API Route → Database/ML Service → Response → UI Update
```

## Database Tables (Prisma Schema)
1. users
2. user_settings
3. watchlists
4. watchlist_items
5. predictions
6. feature_importance
7. backtests
8. market_data
9. model_metrics

## API Endpoints Count
- **Frontend API**: 6 endpoint groups
- **ML Service**: 3 endpoint groups
- **Total**: ~15 unique endpoints

## Test Coverage
- Feature engineering: ✅
- ML models: ✅
- Backtesting: ✅
- Frontend utils: ✅
- API routes: Ready for integration tests
