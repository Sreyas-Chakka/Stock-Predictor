-- CreateTable
CREATE TABLE "users" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "clerkId" TEXT NOT NULL,
    "email" TEXT NOT NULL,
    "firstName" TEXT,
    "lastName" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL
);

-- CreateTable
CREATE TABLE "user_settings" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "userId" TEXT NOT NULL,
    "predictionThreshold" REAL NOT NULL DEFAULT 0.55,
    "transactionCost" REAL NOT NULL DEFAULT 0.001,
    "slippage" REAL NOT NULL DEFAULT 0.0005,
    "stopLoss" REAL,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "user_settings_userId_fkey" FOREIGN KEY ("userId") REFERENCES "users" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "watchlists" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "userId" TEXT NOT NULL,
    "name" TEXT NOT NULL,
    "description" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" DATETIME NOT NULL,
    CONSTRAINT "watchlists_userId_fkey" FOREIGN KEY ("userId") REFERENCES "users" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "watchlist_items" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "watchlistId" TEXT NOT NULL,
    "ticker" TEXT NOT NULL,
    "addedAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "watchlist_items_watchlistId_fkey" FOREIGN KEY ("watchlistId") REFERENCES "watchlists" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "predictions" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "ticker" TEXT NOT NULL,
    "predictionDate" DATETIME NOT NULL,
    "targetDate" DATETIME NOT NULL,
    "probabilityUp" REAL NOT NULL,
    "probabilityDown" REAL NOT NULL,
    "predictedDirection" TEXT NOT NULL,
    "confidence" TEXT NOT NULL,
    "modelType" TEXT NOT NULL,
    "modelVersion" TEXT NOT NULL,
    "features" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- CreateTable
CREATE TABLE "feature_importance" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "ticker" TEXT NOT NULL,
    "predictionDate" DATETIME NOT NULL,
    "featureName" TEXT NOT NULL,
    "importance" REAL NOT NULL,
    "shapValue" REAL NOT NULL,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- CreateTable
CREATE TABLE "backtests" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "userId" TEXT NOT NULL,
    "ticker" TEXT NOT NULL,
    "startDate" DATETIME NOT NULL,
    "endDate" DATETIME NOT NULL,
    "initialCapital" REAL NOT NULL DEFAULT 10000,
    "predictionThreshold" REAL NOT NULL,
    "transactionCost" REAL NOT NULL,
    "slippage" REAL NOT NULL,
    "stopLoss" REAL,
    "finalCapital" REAL NOT NULL,
    "totalReturn" REAL NOT NULL,
    "cagr" REAL NOT NULL,
    "sharpeRatio" REAL NOT NULL,
    "maxDrawdown" REAL NOT NULL,
    "winRate" REAL NOT NULL,
    "totalTrades" INTEGER NOT NULL,
    "equityCurve" TEXT NOT NULL,
    "modelType" TEXT NOT NULL,
    "modelVersion" TEXT NOT NULL,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "backtests_userId_fkey" FOREIGN KEY ("userId") REFERENCES "users" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateTable
CREATE TABLE "market_data" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "ticker" TEXT NOT NULL,
    "date" DATETIME NOT NULL,
    "open" REAL NOT NULL,
    "high" REAL NOT NULL,
    "low" REAL NOT NULL,
    "close" REAL NOT NULL,
    "volume" BIGINT NOT NULL,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- CreateTable
CREATE TABLE "model_metrics" (
    "id" TEXT NOT NULL PRIMARY KEY,
    "modelType" TEXT NOT NULL,
    "modelVersion" TEXT NOT NULL,
    "ticker" TEXT,
    "trainStartDate" DATETIME NOT NULL,
    "trainEndDate" DATETIME NOT NULL,
    "accuracy" REAL NOT NULL,
    "precision" REAL NOT NULL,
    "recall" REAL NOT NULL,
    "f1Score" REAL NOT NULL,
    "rocAuc" REAL NOT NULL,
    "validationResults" TEXT,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- CreateIndex
CREATE UNIQUE INDEX "users_clerkId_key" ON "users"("clerkId");

-- CreateIndex
CREATE UNIQUE INDEX "users_email_key" ON "users"("email");

-- CreateIndex
CREATE UNIQUE INDEX "user_settings_userId_key" ON "user_settings"("userId");

-- CreateIndex
CREATE UNIQUE INDEX "watchlist_items_watchlistId_ticker_key" ON "watchlist_items"("watchlistId", "ticker");

-- CreateIndex
CREATE INDEX "predictions_ticker_predictionDate_idx" ON "predictions"("ticker", "predictionDate");

-- CreateIndex
CREATE INDEX "feature_importance_ticker_predictionDate_idx" ON "feature_importance"("ticker", "predictionDate");

-- CreateIndex
CREATE INDEX "backtests_userId_ticker_idx" ON "backtests"("userId", "ticker");

-- CreateIndex
CREATE INDEX "market_data_ticker_date_idx" ON "market_data"("ticker", "date");

-- CreateIndex
CREATE UNIQUE INDEX "market_data_ticker_date_key" ON "market_data"("ticker", "date");

-- CreateIndex
CREATE INDEX "model_metrics_modelType_modelVersion_idx" ON "model_metrics"("modelType", "modelVersion");
