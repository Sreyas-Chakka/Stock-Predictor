from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import predictions, backtest, data
from app.database import engine
from app.models import db_models

# Create database tables
db_models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Stock Predictor ML API",
    description="Machine Learning service for stock predictions and backtesting",
    version="1.0.0",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3006"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(predictions.router, prefix="/predictions", tags=["predictions"])
app.include_router(backtest.router, prefix="/backtest", tags=["backtest"])
app.include_router(data.router, prefix="/data", tags=["data"])


@app.get("/")
async def root():
    return {
        "message": "Stock Predictor ML API",
        "version": "1.0.0",
        "docs": "/docs",
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
