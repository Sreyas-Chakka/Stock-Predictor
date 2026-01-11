# API Documentation

## Next.js API Routes

Base URL: `http://localhost:3000/api`

### Authentication

All API routes (except webhooks) require authentication via Clerk. Include the Clerk session token in your requests.

---

## Watchlists

### Create Watchlist

**POST** `/watchlists`

Create a new watchlist for the authenticated user.

**Request Body:**
```json
{
  "name": "Tech Stocks",
  "description": "My favorite technology companies"
}
```

**Response:**
```json
{
  "watchlist": {
    "id": "clx...",
    "name": "Tech Stocks",
    "description": "My favorite technology companies",
    "items": [],
    "createdAt": "2024-01-10T12:00:00Z",
    "updatedAt": "2024-01-10T12:00:00Z"
  }
}
```

### Get Watchlists

**GET** `/watchlists`

Retrieve all watchlists for the authenticated user.

**Response:**
```json
{
  "watchlists": [
    {
      "id": "clx...",
      "name": "Tech Stocks",
      "items": [
        {
          "id": "clx...",
          "ticker": "AAPL",
          "addedAt": "2024-01-10T12:00:00Z"
        }
      ]
    }
  ]
}
```

### Add Ticker to Watchlist

**POST** `/watchlists/{id}/items`

Add a ticker to a specific watchlist.

**Request Body:**
```json
{
  "ticker": "AAPL"
}
```

**Response:**
```json
{
  "item": {
    "id": "clx...",
    "ticker": "AAPL",
    "addedAt": "2024-01-10T12:00:00Z"
  }
}
```

### Remove Ticker from Watchlist

**DELETE** `/watchlists/{id}/items?ticker=AAPL`

Remove a ticker from a watchlist.

---

## Predictions

### Get Latest Prediction

**GET** `/predictions/latest?ticker=AAPL`

Get the latest prediction for a ticker.

**Response:**
```json
{
  "prediction": {
    "ticker": "AAPL",
    "predictionDate": "2024-01-10T12:00:00Z",
    "targetDate": "2024-01-11T00:00:00Z",
    "probabilityUp": 0.65,
    "probabilityDown": 0.35,
    "predictedDirection": "UP",
    "confidence": "MEDIUM",
    "modelType": "gradient_boosting",
    "modelVersion": "20240110_120000"
  },
  "featureImportance": [
    {
      "featureName": "rsi",
      "importance": 0.25,
      "shapValue": 0.15
    }
  ]
}
```

---

## Backtests

### Run Backtest

**POST** `/backtests/run`

Run a backtest for a ticker with user settings.

**Request Body:**
```json
{
  "ticker": "AAPL",
  "startDate": "2023-01-01",
  "endDate": "2024-01-01",
  "initialCapital": 10000
}
```

**Response:**
```json
{
  "backtest": {
    "id": "clx...",
    "ticker": "AAPL",
    "startDate": "2023-01-01T00:00:00Z",
    "endDate": "2024-01-01T00:00:00Z",
    "initialCapital": 10000,
    "finalCapital": 12500,
    "totalReturn": 0.25,
    "cagr": 0.23,
    "sharpeRatio": 1.45,
    "maxDrawdown": -0.15,
    "winRate": 0.58,
    "totalTrades": 45,
    "equityCurve": [
      {"date": "2023-01-01", "equity": 10000},
      {"date": "2023-01-02", "equity": 10050}
    ],
    "modelType": "gradient_boosting",
    "modelVersion": "20240110_120000"
  }
}
```

### Get Backtests

**GET** `/backtests/run?ticker=AAPL`

Get historical backtest results.

**Response:**
```json
{
  "backtests": [...]
}
```

---

## Settings

### Get User Settings

**GET** `/me/settings`

Get current user's trading settings.

**Response:**
```json
{
  "settings": {
    "predictionThreshold": 0.55,
    "transactionCost": 0.001,
    "slippage": 0.0005,
    "stopLoss": 0.05
  }
}
```

### Update Settings

**PUT** `/me/settings`

Update user settings.

**Request Body:**
```json
{
  "predictionThreshold": 0.6,
  "transactionCost": 0.002,
  "slippage": 0.001,
  "stopLoss": null
}
```

---

## FastAPI ML Service

Base URL: `http://localhost:8000`

### Generate Prediction

**POST** `/predictions/latest`

**Request Body:**
```json
{
  "ticker": "AAPL"
}
```

### Run Backtest

**POST** `/backtest/run`

**Request Body:**
```json
{
  "ticker": "AAPL",
  "start_date": "2023-01-01",
  "end_date": "2024-01-01",
  "initial_capital": 10000,
  "prediction_threshold": 0.55,
  "transaction_cost": 0.001,
  "slippage": 0.0005,
  "stop_loss": 0.05
}
```

### Fetch Market Data

**POST** `/data/fetch`

**Request Body:**
```json
{
  "ticker": "AAPL",
  "start_date": "2023-01-01",
  "end_date": "2024-01-01"
}
```

### Get Cached Data

**GET** `/data/cached/AAPL?start_date=2023-01-01&end_date=2024-01-01`

---

## Error Responses

All endpoints return standard error responses:

```json
{
  "error": "Error message",
  "details": "Additional details (optional)"
}
```

**Common Status Codes:**
- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `404` - Not Found
- `500` - Internal Server Error
