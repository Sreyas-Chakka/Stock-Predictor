import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
import joblib
import os
from typing import Tuple, Dict
from datetime import datetime
from app.config import settings
import shap


class StockPredictor:
    """Base class for stock prediction models."""
    
    def __init__(self, model_type: str = "logistic_regression"):
        self.model_type = model_type
        self.model = None
        self.model_version = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.feature_names = None
        self.explainer = None
        
        if model_type == "logistic_regression":
            self.model = LogisticRegression(
                random_state=42,
                max_iter=1000,
                class_weight='balanced'
            )
        elif model_type == "gradient_boosting":
            self.model = GradientBoostingClassifier(
                n_estimators=100,
                learning_rate=0.1,
                max_depth=5,
                random_state=42
            )
        else:
            raise ValueError(f"Unknown model type: {model_type}")
    
    def train(self, X: pd.DataFrame, y: pd.Series):
        """Train the model."""
        self.feature_names = X.columns.tolist()
        self.model.fit(X, y)
        
        # Create SHAP explainer for tree-based models
        if self.model_type == "gradient_boosting":
            self.explainer = shap.TreeExplainer(self.model)
    
    def predict_proba(self, X: pd.DataFrame) -> np.ndarray:
        """Predict probabilities."""
        return self.model.predict_proba(X)
    
    def predict(self, X: pd.DataFrame) -> np.ndarray:
        """Predict class labels."""
        return self.model.predict(X)
    
    def get_feature_importance(self) -> Dict[str, float]:
        """Get feature importance."""
        if self.model_type == "gradient_boosting":
            importance = dict(zip(self.feature_names, self.model.feature_importances_))
            return dict(sorted(importance.items(), key=lambda x: x[1], reverse=True))
        elif self.model_type == "logistic_regression":
            # Use absolute coefficients for logistic regression
            importance = dict(zip(self.feature_names, np.abs(self.model.coef_[0])))
            return dict(sorted(importance.items(), key=lambda x: x[1], reverse=True))
        return {}
    
    def get_shap_values(self, X: pd.DataFrame) -> Tuple[np.ndarray, Dict[str, float]]:
        """Get SHAP values for predictions."""
        if self.explainer is None:
            return None, {}
        
        shap_values = self.explainer.shap_values(X)
        
        # For binary classification, get SHAP values for positive class
        if len(shap_values.shape) == 3:
            shap_values = shap_values[:, :, 1]
        
        # Get mean absolute SHAP values for each feature
        mean_shap = np.abs(shap_values).mean(axis=0)
        shap_importance = dict(zip(self.feature_names, mean_shap))
        shap_importance = dict(sorted(shap_importance.items(), key=lambda x: x[1], reverse=True))
        
        return shap_values, shap_importance
    
    def save(self, ticker: str = "general"):
        """Save model to disk."""
        model_dir = settings.model_save_dir
        filename = f"{self.model_type}_{ticker}_{self.model_version}.joblib"
        filepath = os.path.join(model_dir, filename)
        
        joblib.dump({
            'model': self.model,
            'model_type': self.model_type,
            'model_version': self.model_version,
            'feature_names': self.feature_names,
        }, filepath)
        
        return filepath
    
    @classmethod
    def load(cls, filepath: str):
        """Load model from disk."""
        data = joblib.load(filepath)
        
        predictor = cls(model_type=data['model_type'])
        predictor.model = data['model']
        predictor.model_version = data['model_version']
        predictor.feature_names = data['feature_names']
        
        # Recreate explainer for tree models
        if predictor.model_type == "gradient_boosting":
            predictor.explainer = shap.TreeExplainer(predictor.model)
        
        return predictor


def walk_forward_validation(
    X: pd.DataFrame,
    y: pd.Series,
    model_type: str = "gradient_boosting",
    n_splits: int = 5
) -> Tuple[StockPredictor, Dict[str, float]]:
    """
    Perform walk-forward (time-series) cross-validation.
    Returns trained model and validation metrics.
    """
    tscv = TimeSeriesSplit(n_splits=n_splits)
    
    all_predictions = []
    all_actuals = []
    fold_metrics = []
    
    for fold, (train_idx, val_idx) in enumerate(tscv.split(X)):
        X_train, X_val = X.iloc[train_idx], X.iloc[val_idx]
        y_train, y_val = y.iloc[train_idx], y.iloc[val_idx]
        
        # Train model
        predictor = StockPredictor(model_type=model_type)
        predictor.train(X_train, y_train)
        
        # Predict on validation set
        y_pred = predictor.predict(X_val)
        y_pred_proba = predictor.predict_proba(X_val)[:, 1]
        
        # Calculate metrics
        fold_acc = accuracy_score(y_val, y_pred)
        fold_prec = precision_score(y_val, y_pred, zero_division=0)
        fold_rec = recall_score(y_val, y_pred, zero_division=0)
        fold_f1 = f1_score(y_val, y_pred, zero_division=0)
        fold_auc = roc_auc_score(y_val, y_pred_proba)
        
        fold_metrics.append({
            'fold': fold + 1,
            'accuracy': fold_acc,
            'precision': fold_prec,
            'recall': fold_rec,
            'f1': fold_f1,
            'auc': fold_auc
        })
        
        all_predictions.extend(y_pred)
        all_actuals.extend(y_val)
    
    # Train final model on all data
    final_predictor = StockPredictor(model_type=model_type)
    final_predictor.train(X, y)
    
    # Calculate overall metrics
    overall_metrics = {
        'accuracy': accuracy_score(all_actuals, all_predictions),
        'precision': precision_score(all_actuals, all_predictions, zero_division=0),
        'recall': recall_score(all_actuals, all_predictions, zero_division=0),
        'f1': f1_score(all_actuals, all_predictions, zero_division=0),
        'fold_results': fold_metrics
    }
    
    return final_predictor, overall_metrics


def train_ensemble_models(
    X: pd.DataFrame,
    y: pd.Series
) -> Tuple[StockPredictor, StockPredictor, Dict]:
    """
    Train both baseline and improved models.
    Returns baseline model, improved model, and comparison metrics.
    """
    # Train baseline (logistic regression)
    baseline_predictor, baseline_metrics = walk_forward_validation(
        X, y, model_type="logistic_regression"
    )
    
    # Train improved model (gradient boosting)
    improved_predictor, improved_metrics = walk_forward_validation(
        X, y, model_type="gradient_boosting"
    )
    
    comparison = {
        'baseline': {
            'model_type': 'logistic_regression',
            'metrics': baseline_metrics
        },
        'improved': {
            'model_type': 'gradient_boosting',
            'metrics': improved_metrics
        }
    }
    
    return baseline_predictor, improved_predictor, comparison
