# Stock Predictor - Screenshot Placeholders

## Landing Page
![Landing Page](./screenshots/landing.png)
*Main landing page with features overview and sign up/sign in buttons*

---

## Dashboard
![Dashboard](./screenshots/dashboard.png)
*Main dashboard showing watchlists with latest predictions and confidence levels*

Key Features Shown:
- Multiple watchlists displayed as cards
- Real-time predictions for each ticker
- Confidence indicators (HIGH/MEDIUM/LOW)
- Quick action buttons to run backtests
- Top contributing features for each prediction

---

## Watchlist Management
![Watchlist Management](./screenshots/watchlist.png)
*Watchlist creation and management interface*

Features:
- Create new watchlists with descriptions
- Add/remove tickers easily
- View all tickers in each watchlist
- Quick ticker search

---

## Backtest Results
![Backtest Results](./screenshots/backtest.png)
*Comprehensive backtest results with performance metrics*

Displayed Metrics:
- Total Return & CAGR
- Sharpe Ratio
- Maximum Drawdown
- Win Rate & Total Trades
- Initial vs Final Capital

---

## Equity Curve Chart
![Equity Curve](./screenshots/equity-curve.png)
*Interactive equity curve showing portfolio value over time*

Features:
- Line chart showing capital growth
- Date range selector
- Hover tooltips with exact values
- Comparison to buy-and-hold

---

## Prediction Details
![Prediction Details](./screenshots/prediction-detail.png)
*Detailed view of ML prediction with explainability*

Includes:
- Probability scores (UP/DOWN)
- Confidence level with color coding
- Model type and version
- Top 5 SHAP feature importance values
- Feature contribution visualization

---

## Settings Page
![Settings](./screenshots/settings.png)
*User settings for trading parameters*

Customizable Settings:
- Prediction threshold slider
- Transaction cost input
- Slippage configuration
- Optional stop-loss percentage

---

## Feature Importance Visualization
![Feature Importance](./screenshots/feature-importance.png)
*Bar chart showing which features drive predictions*

Shows:
- SHAP values for top features
- Positive/negative contribution
- Feature names and descriptions
- Sortable by importance

---

## Mobile Responsive Views
![Mobile Dashboard](./screenshots/mobile-dashboard.png)
*Dashboard optimized for mobile devices*

![Mobile Backtest](./screenshots/mobile-backtest.png)
*Backtest results on mobile with touch-friendly controls*

---

## Authentication
![Sign In](./screenshots/signin.png)
*Clerk-powered sign in page*

![Sign Up](./screenshots/signup.png)
*User registration with email verification*

---

## Loading States
![Loading Prediction](./screenshots/loading.png)
*Skeleton loaders and loading indicators for better UX*

---

## Error States
![Error Message](./screenshots/error.png)
*User-friendly error messages with actionable solutions*

---

## To capture actual screenshots:

1. Start the application:
   ```bash
   npm run dev
   ```

2. Navigate to each page and capture screenshots

3. Save screenshots to `/screenshots/` directory with these names:
   - landing.png
   - dashboard.png
   - watchlist.png
   - backtest.png
   - equity-curve.png
   - prediction-detail.png
   - settings.png
   - feature-importance.png
   - mobile-dashboard.png
   - mobile-backtest.png
   - signin.png
   - signup.png
   - loading.png
   - error.png

4. Update this file with actual images

## Screenshot Guidelines

- Use consistent viewport size (1920x1080 for desktop)
- Mobile screenshots at 375x667 (iPhone SE)
- Capture realistic data (use sample tickers: AAPL, MSFT, GOOGL, TSLA)
- Show positive AND negative returns for authenticity
- Include timestamps showing recency
- Ensure no sensitive API keys are visible
- Use high-quality PNG format
- Optimize file sizes for web
