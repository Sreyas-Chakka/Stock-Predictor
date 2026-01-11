# Quick Reference Guide

## Quick Start Commands

```bash
# Setup (first time only)
chmod +x setup.sh && ./setup.sh

# Start everything
npm run dev

# Or start individually:
npm run dev:web      # Frontend only
npm run dev:ml       # ML service only

# Database
npm run db:migrate   # Run migrations
npm run db:generate  # Generate Prisma client
npm run db:studio    # Open Prisma Studio

# Testing
npm test            # All tests
npm run test:web    # Frontend tests
npm run test:ml     # ML service tests
```

## Important URLs

| Service | URL | Description |
|---------|-----|-------------|
| Frontend | http://localhost:3000 | Main application |
| ML API | http://localhost:8000 | FastAPI service |
| API Docs | http://localhost:8000/docs | Interactive API docs |
| Database UI | http://localhost:5555 | Prisma Studio |

## Environment Variables

### Required for Frontend (.env)
```bash
DATABASE_URL="postgresql://..."
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=pk_test_...
CLERK_SECRET_KEY=sk_test_...
NEXT_PUBLIC_ML_API_URL=http://localhost:8000
```

### Required for ML Service (.env)
```bash
DATABASE_URL="postgresql://..."
ALPHA_VANTAGE_API_KEY=your_key_here
# OR use Polygon/Finnhub
```

## Common Tasks

### Add New Ticker to Watchlist
1. Navigate to /watchlist
2. Click "Add Ticker" on desired watchlist
3. Enter ticker symbol (e.g., AAPL)
4. Click "Add"

### Run Backtest
1. Go to /backtest
2. Enter ticker symbol
3. Select date range
4. Click "Run Backtest"
5. View results and equity curve

### Adjust Settings
1. Navigate to /settings
2. Adjust sliders/inputs:
   - Prediction Threshold (0.5-1.0)
   - Transaction Cost (0-0.1)
   - Slippage (0-0.1)
   - Stop Loss (optional)
3. Click "Save Settings"

## API Quick Reference

### Get Latest Prediction
```bash
curl -X GET "http://localhost:3000/api/predictions/latest?ticker=AAPL" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Run Backtest
```bash
curl -X POST "http://localhost:3000/api/backtests/run" \
  -H "Content-Type: application/json" \
  -d '{
    "ticker": "AAPL",
    "startDate": "2023-01-01",
    "endDate": "2024-01-01"
  }'
```

### Create Watchlist
```bash
curl -X POST "http://localhost:3000/api/watchlists" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Tech Stocks",
    "description": "My tech watchlist"
  }'
```

## File Locations

### Frontend
- Pages: `apps/web/src/app/(dashboard)/*/page.tsx`
- API Routes: `apps/web/src/app/api/*/route.ts`
- Components: `apps/web/src/components/`
- Utils: `apps/web/src/lib/`
- Types: `apps/web/src/types/`
- Database Schema: `apps/web/prisma/schema.prisma`

### ML Service
- Main App: `services/ml/app/main.py`
- API Routes: `services/ml/app/routers/`
- Models: `services/ml/app/ml/models.py`
- Features: `services/ml/app/features/engineering.py`
- Backtest: `services/ml/app/backtest/engine.py`
- Tests: `services/ml/tests/`

## Database Schema Quick Ref

### Main Tables
- `users` - User accounts
- `user_settings` - Trading preferences
- `watchlists` - User watchlists
- `watchlist_items` - Tickers in watchlists
- `predictions` - ML predictions
- `feature_importance` - SHAP values
- `backtests` - Backtest results
- `market_data` - OHLCV data cache

### Key Relations
```
User → UserSettings (1:1)
User → Watchlists (1:N)
Watchlist → WatchlistItems (1:N)
User → Backtests (1:N)
```

## Feature Engineering

### Available Features
- Returns: `returns`, `log_returns`
- Moving Averages: `ma_5`, `ma_10`, `ma_20`, `ma_50`
- Volatility: `volatility_5`, `volatility_10`, `volatility_20`
- Technical: `rsi`, `macd`, `macd_signal`, `macd_hist`
- Bollinger: `bb_width`, `bb_position`
- Momentum: `momentum_1`, `momentum_5`, `momentum_10`, `momentum_20`
- Volume: `volume_ratio`, `obv_ma`

### Adding New Feature
Edit `services/ml/app/features/engineering.py`:
```python
def calculate_my_feature(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df['my_feature'] = ...  # your calculation
    return df

# Add to engineer_features()
# Add to get_feature_columns()
```

## Troubleshooting

### Database Connection Failed
```bash
docker-compose restart postgres
# Wait 5 seconds
cd apps/web && npx prisma db push
```

### Module Not Found (Python)
```bash
cd services/ml
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Port Already in Use
```bash
# Find process
lsof -ti:3000  # or :8000
kill -9 <PID>

# Or use different port
PORT=3001 npm run dev
```

### Clerk Authentication Issues
1. Check keys in `.env`
2. Verify `NEXT_PUBLIC_*` vars start with `NEXT_PUBLIC_`
3. Restart dev server after .env changes
4. Check Clerk dashboard for app status

## Performance Tips

### Database
- Use indexes (already configured in schema)
- Limit query results
- Use `select` to fetch only needed fields
- Cache frequently accessed data

### API
- Debounce user input
- Use pagination for large lists
- Cache prediction results
- Batch requests when possible

### Frontend
- Use React.memo for heavy components
- Implement virtual scrolling for long lists
- Lazy load charts
- Optimize images

## Keyboard Shortcuts

### Development
- `Ctrl+C` - Stop dev server
- `Cmd+Shift+P` - VS Code command palette
- `Cmd+K Cmd+T` - Change theme

### Prisma Studio
- `Ctrl+K` - Search tables
- `Ctrl+Enter` - Execute query

## Git Workflow

```bash
# Create feature branch
git checkout -b feature/my-feature

# Make changes and commit
git add .
git commit -m "feat: add new feature"

# Push to remote
git push origin feature/my-feature

# Create pull request on GitHub
```

## Useful Code Snippets

### Frontend: Fetch with Error Handling
```typescript
try {
  const { data } = await axios.get('/api/endpoint')
  // handle success
} catch (error) {
  console.error('Error:', error)
  alert('Operation failed')
}
```

### Backend: Protected Route
```typescript
import { requireAuth } from '@/lib/auth'

export async function GET(req: NextRequest) {
  const user = await requireAuth()
  // user is authenticated
}
```

### ML: Train and Save Model
```python
from app.ml.models import StockPredictor

predictor = StockPredictor(model_type="gradient_boosting")
predictor.train(X, y)
filepath = predictor.save(ticker="AAPL")
```

## Support Resources

- README.md - Overview and setup
- ARCHITECTURE.md - System design
- API.md - API documentation
- DEVELOPMENT.md - Dev guidelines
- STRUCTURE.md - File organization
- CHECKLIST.md - Implementation status

## Next Steps After Setup

1. ✅ Configure API keys in .env
2. ✅ Start all services
3. ✅ Create account and login
4. ✅ Create first watchlist
5. ✅ Add some tickers (AAPL, MSFT, GOOGL)
6. ✅ View predictions
7. ✅ Run your first backtest
8. ✅ Customize settings
9. ✅ Explore the code
10. ✅ Start building!

---

**Quick Tip:** Keep this file bookmarked for easy reference during development!
