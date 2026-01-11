from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.schemas import PredictionRequest, PredictionResponse, FeatureImportanceResponse
from app.data.fetcher import get_stock_data
from app.features.engineering import engineer_features, prepare_ml_data, get_feature_columns
from app.ml.models import StockPredictor
from datetime import datetime, timedelta
import pandas as pd
import numpy as np
import uuid
from app.models.db_models import Prediction, FeatureImportance

router = APIRouter()


@router.post("/latest", response_model=dict)
async def get_latest_prediction(
    request: PredictionRequest,
    db: Session = Depends(get_db)
):
    """Get or generate latest prediction for a ticker."""
    ticker = request.ticker.upper()
    
    try:
        # Check if we have a recent prediction (within last day)
        recent_prediction = db.query(Prediction).filter(
            Prediction.ticker == ticker,
            Prediction.prediction_date >= datetime.now() - timedelta(days=1)
        ).order_by(Prediction.prediction_date.desc()).first()
        
        if recent_prediction:
            # Get feature importance
            features = db.query(FeatureImportance).filter(
                FeatureImportance.ticker == ticker,
                FeatureImportance.prediction_date == recent_prediction.prediction_date
            ).order_by(FeatureImportance.importance.desc()).limit(5).all()
            
            return {
                "prediction": recent_prediction,
                "featureImportance": features
            }
        
        # Generate new prediction
        # Fetch data
        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=365)).strftime("%Y-%m-%d")
        
        df = get_stock_data(ticker, start_date, end_date, db)
        
        # Engineer features
        df_features = engineer_features(df)
        X, y = prepare_ml_data(df_features)
        
        # Train model (in production, you'd load a pre-trained model)
        predictor = StockPredictor(model_type="gradient_boosting")
        predictor.train(X[:-1], y[:-1])  # Train on all but last row
        
        # Predict on latest data
        X_latest = X.tail(1)
        prob = predictor.predict_proba(X_latest)[0]
        prob_down, prob_up = prob[0], prob[1]
        
        predicted_direction = "UP" if prob_up > 0.5 else "DOWN"
        
        # Determine confidence
        max_prob = max(prob_up, prob_down)
        if max_prob >= 0.7:
            confidence = "HIGH"
        elif max_prob >= 0.6:
            confidence = "MEDIUM"
        else:
            confidence = "LOW"
        
        # Get SHAP values
        shap_values, shap_importance = predictor.get_shap_values(X_latest)
        
        # Save prediction
        prediction_date = datetime.now()
        target_date = prediction_date + timedelta(days=1)
        
        prediction = Prediction(
            id=str(uuid.uuid4()),
            ticker=ticker,
            prediction_date=prediction_date,
            target_date=target_date,
            probability_up=float(prob_up),
            probability_down=float(prob_down),
            predicted_direction=predicted_direction,
            confidence=confidence,
            model_type=predictor.model_type,
            model_version=predictor.model_version,
            features=X_latest.iloc[0].to_dict()
        )
        db.add(prediction)
        
        # Save feature importance
        feature_importance_records = []
        for feature_name, shap_val in list(shap_importance.items())[:10]:
            fi = FeatureImportance(
                id=str(uuid.uuid4()),
                ticker=ticker,
                prediction_date=prediction_date,
                feature_name=feature_name,
                importance=float(shap_val),
                shap_value=float(shap_values[0][get_feature_columns().index(feature_name)])
            )
            db.add(fi)
            feature_importance_records.append(fi)
        
        db.commit()
        
        return {
            "prediction": prediction,
            "featureImportance": feature_importance_records[:5]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating prediction: {str(e)}")


@router.get("/history/{ticker}")
async def get_prediction_history(
    ticker: str,
    limit: int = 30,
    db: Session = Depends(get_db)
):
    """Get historical predictions for a ticker."""
    predictions = db.query(Prediction).filter(
        Prediction.ticker == ticker.upper()
    ).order_by(Prediction.prediction_date.desc()).limit(limit).all()
    
    return {"predictions": predictions}
