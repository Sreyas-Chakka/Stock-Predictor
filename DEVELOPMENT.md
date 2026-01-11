# Development Guide

## Getting Started

### Quick Start

```bash
# Clone the repository
cd stock-predictor

# Run setup script
chmod +x setup.sh
./setup.sh

# Configure environment variables
# Edit .env file with your API keys

# Start development servers
npm run dev
```

Visit:
- Frontend: http://localhost:3000
- ML API: http://localhost:8000/docs

### Manual Setup

If the setup script doesn't work, follow these steps:

1. **Install Dependencies**
   ```bash
   # Root
   npm install
   
   # Frontend
   cd apps/web
   npm install
   
   # ML Service
   cd ../../services/ml
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Setup Database**
   ```bash
   # Start PostgreSQL
   docker-compose up -d postgres
   
   # Run migrations
   cd apps/web
   npx prisma generate
   npx prisma db push
   ```

3. **Configure Environment**
   - Copy `.env.example` to `.env`
   - Add your Clerk keys
   - Add market data API key

## Development Workflow

### Running the Application

**Option 1: All services together**
```bash
npm run dev
```

**Option 2: Separate terminals**
```bash
# Terminal 1: Frontend
cd apps/web
npm run dev

# Terminal 2: ML Service
cd services/ml
source venv/bin/activate
uvicorn app.main:app --reload --port 8000

# Terminal 3: Database (if needed)
docker-compose up postgres
```

### Database Operations

**View Database**
```bash
cd apps/web
npx prisma studio
```

**Create Migration**
```bash
cd apps/web
npx prisma migrate dev --name add_new_feature
```

**Reset Database**
```bash
cd apps/web
npx prisma migrate reset
```

### Testing

**Frontend Tests**
```bash
cd apps/web
npm test
npm test:watch  # Watch mode
```

**ML Service Tests**
```bash
cd services/ml
source venv/bin/activate
pytest
pytest -v  # Verbose
pytest tests/test_features.py  # Specific file
pytest --cov  # With coverage
```

## Code Structure

### Frontend Structure
```
apps/web/
├── src/
│   ├── app/                    # Next.js app router
│   │   ├── (auth)/            # Auth pages
│   │   ├── (dashboard)/       # Protected pages
│   │   ├── api/               # API routes
│   │   └── layout.tsx         # Root layout
│   ├── components/            # React components
│   ├── lib/                   # Utilities
│   │   ├── prisma.ts         # Database client
│   │   ├── auth.ts           # Auth helpers
│   │   └── utils.ts          # Helper functions
│   └── types/                 # TypeScript types
├── prisma/
│   └── schema.prisma          # Database schema
└── public/                    # Static files
```

### ML Service Structure
```
services/ml/
├── app/
│   ├── main.py               # FastAPI app
│   ├── config.py             # Configuration
│   ├── database.py           # Database setup
│   ├── models/               # Data models
│   │   ├── db_models.py      # SQLAlchemy models
│   │   └── schemas.py        # Pydantic schemas
│   ├── routers/              # API endpoints
│   │   ├── predictions.py    # Prediction routes
│   │   ├── backtest.py       # Backtest routes
│   │   └── data.py           # Data routes
│   ├── data/                 # Data fetching
│   │   └── fetcher.py        # Market data
│   ├── features/             # Feature engineering
│   │   └── engineering.py    # Technical indicators
│   ├── ml/                   # Machine learning
│   │   └── models.py         # ML models
│   └── backtest/             # Backtesting
│       └── engine.py         # Backtest engine
└── tests/                    # Unit tests
```

## Adding New Features

### Adding a New API Endpoint (Frontend)

1. Create route handler:
```typescript
// apps/web/src/app/api/myfeature/route.ts
import { NextRequest, NextResponse } from 'next/server'
import { requireAuth } from '@/lib/auth'
import { prisma } from '@/lib/prisma'

export async function GET(req: NextRequest) {
  const user = await requireAuth()
  // Your logic here
  return NextResponse.json({ data: 'result' })
}
```

2. Add type definitions:
```typescript
// apps/web/src/types/index.ts
export interface MyFeature {
  id: string
  // ... fields
}
```

3. Use in component:
```typescript
// apps/web/src/app/(dashboard)/mypage/page.tsx
'use client'
import axios from 'axios'

export default function MyPage() {
  const fetchData = async () => {
    const { data } = await axios.get('/api/myfeature')
    // ... use data
  }
  // ... component
}
```

### Adding a New ML Endpoint

1. Create router:
```python
# services/ml/app/routers/myfeature.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db

router = APIRouter()

@router.post("/process")
async def process_data(db: Session = Depends(get_db)):
    # Your ML logic
    return {"result": "data"}
```

2. Register router:
```python
# services/ml/app/main.py
from app.routers import myfeature

app.include_router(myfeature.router, prefix="/myfeature", tags=["myfeature"])
```

### Adding Database Tables

1. Update Prisma schema:
```prisma
// apps/web/prisma/schema.prisma
model MyModel {
  id        String   @id @default(cuid())
  field     String
  createdAt DateTime @default(now())
  
  @@map("my_models")
}
```

2. Create migration:
```bash
cd apps/web
npx prisma migrate dev --name add_my_model
```

3. Use in code:
```typescript
const items = await prisma.myModel.findMany()
```

## Common Tasks

### Adding a New Technical Indicator

Edit `services/ml/app/features/engineering.py`:

```python
def calculate_my_indicator(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # Calculate indicator
    df['my_indicator'] = ...
    return df

def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    # ... existing code
    df = calculate_my_indicator(df)
    return df

def get_feature_columns() -> list:
    return [
        # ... existing features
        'my_indicator',
    ]
```

### Customizing the Model

Edit `services/ml/app/ml/models.py`:

```python
class StockPredictor:
    def __init__(self, model_type: str = "logistic_regression"):
        if model_type == "my_custom_model":
            self.model = MyCustomModel(
                # custom parameters
            )
```

### Adding New User Settings

1. Update Prisma schema:
```prisma
model UserSettings {
  // ... existing fields
  myNewSetting Float @default(0.5)
}
```

2. Update frontend form:
```typescript
// apps/web/src/app/(dashboard)/settings/page.tsx
<input
  type="number"
  value={settings.myNewSetting}
  onChange={(e) => setSettings({...settings, myNewSetting: parseFloat(e.target.value)})}
/>
```

## Debugging

### Frontend Debugging

**VS Code Launch Config:**
```json
{
  "type": "node",
  "request": "launch",
  "name": "Next.js: debug server-side",
  "runtimeExecutable": "npm",
  "runtimeArgs": ["run", "dev"],
  "port": 9229,
  "cwd": "${workspaceFolder}/apps/web"
}
```

**Browser DevTools:**
- React DevTools extension
- Console for client-side errors
- Network tab for API calls

### ML Service Debugging

**Add logging:**
```python
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug("Debug message")
```

**VS Code Launch Config:**
```json
{
  "name": "FastAPI: Debug",
  "type": "python",
  "request": "launch",
  "module": "uvicorn",
  "args": ["app.main:app", "--reload"],
  "cwd": "${workspaceFolder}/services/ml"
}
```

**Interactive API Docs:**
Visit http://localhost:8000/docs to test endpoints

## Performance Tips

1. **Database Queries**
   - Use indexes on frequently queried columns
   - Use `include` to fetch related data in one query
   - Limit results with `take`

2. **API Calls**
   - Cache predictions for recent requests
   - Use SWR or React Query for client-side caching
   - Batch requests where possible

3. **ML Models**
   - Save trained models to disk
   - Load models once at startup
   - Use async processing for long tasks

## Troubleshooting

### Common Issues

**Database Connection Error**
```bash
# Check if PostgreSQL is running
docker-compose ps

# Restart database
docker-compose restart postgres

# Check connection string in .env
DATABASE_URL="postgresql://postgres:password@localhost:5432/stock_predictor"
```

**Clerk Authentication Not Working**
- Verify keys in `.env`
- Check CORS settings
- Ensure middleware is configured

**ML Service Import Errors**
```bash
# Activate virtual environment
cd services/ml
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

**Frontend Build Errors**
```bash
# Clear Next.js cache
cd apps/web
rm -rf .next
npm run build
```

## Best Practices

1. **Always run tests before committing**
2. **Use TypeScript types strictly**
3. **Write descriptive commit messages**
4. **Keep functions small and focused**
5. **Document complex logic**
6. **Handle errors gracefully**
7. **Validate user input**
8. **Use environment variables for config**

## Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Prisma Documentation](https://www.prisma.io/docs)
- [Clerk Documentation](https://clerk.com/docs)
- [scikit-learn Documentation](https://scikit-learn.org/)
- [SHAP Documentation](https://shap.readthedocs.io/)
