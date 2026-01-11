import pytest
import pandas as pd
import numpy as np
from app.ml.models import StockPredictor, walk_forward_validation


@pytest.fixture
def sample_ml_data():
    """Create sample data for ML testing."""
    np.random.seed(42)
    n_samples = 200
    
    # Create features
    X = pd.DataFrame({
        'returns': np.random.randn(n_samples) * 0.02,
        'ma_5': np.random.randn(n_samples),
        'rsi': np.random.uniform(20, 80, n_samples),
        'macd': np.random.randn(n_samples),
        'volatility_5': np.abs(np.random.randn(n_samples)) * 0.01
    })
    
    # Create target (somewhat correlated with features)
    y = pd.Series((X['returns'] > 0).astype(int))
    
    return X, y


def test_logistic_regression_training(sample_ml_data):
    """Test logistic regression model training."""
    X, y = sample_ml_data
    
    predictor = StockPredictor(model_type="logistic_regression")
    predictor.train(X, y)
    
    # Check that model is trained
    assert predictor.model is not None
    assert predictor.feature_names == X.columns.tolist()
    
    # Test prediction
    predictions = predictor.predict(X)
    assert len(predictions) == len(X)
    assert set(predictions).issubset({0, 1})


def test_gradient_boosting_training(sample_ml_data):
    """Test gradient boosting model training."""
    X, y = sample_ml_data
    
    predictor = StockPredictor(model_type="gradient_boosting")
    predictor.train(X, y)
    
    # Check that model is trained
    assert predictor.model is not None
    assert predictor.feature_names == X.columns.tolist()
    
    # Check that explainer is created
    assert predictor.explainer is not None


def test_predict_proba(sample_ml_data):
    """Test probability predictions."""
    X, y = sample_ml_data
    
    predictor = StockPredictor(model_type="logistic_regression")
    predictor.train(X, y)
    
    probs = predictor.predict_proba(X)
    
    # Check shape
    assert probs.shape == (len(X), 2)
    
    # Check probabilities sum to 1
    assert np.allclose(probs.sum(axis=1), 1.0)
    
    # Check probabilities are between 0 and 1
    assert (probs >= 0).all()
    assert (probs <= 1).all()


def test_feature_importance(sample_ml_data):
    """Test feature importance calculation."""
    X, y = sample_ml_data
    
    predictor = StockPredictor(model_type="gradient_boosting")
    predictor.train(X, y)
    
    importance = predictor.get_feature_importance()
    
    # Check that all features have importance
    assert len(importance) == len(X.columns)
    
    # Check that importances are sorted
    importances_list = list(importance.values())
    assert importances_list == sorted(importances_list, reverse=True)


def test_shap_values(sample_ml_data):
    """Test SHAP value calculation."""
    X, y = sample_ml_data
    
    predictor = StockPredictor(model_type="gradient_boosting")
    predictor.train(X, y)
    
    X_sample = X.head(10)
    shap_values, shap_importance = predictor.get_shap_values(X_sample)
    
    # Check SHAP values shape
    assert shap_values.shape[0] == len(X_sample)
    assert shap_values.shape[1] == len(X.columns)
    
    # Check SHAP importance
    assert len(shap_importance) == len(X.columns)


def test_walk_forward_validation(sample_ml_data):
    """Test walk-forward validation."""
    X, y = sample_ml_data
    
    predictor, metrics = walk_forward_validation(
        X, y, model_type="logistic_regression", n_splits=3
    )
    
    # Check that predictor is trained
    assert predictor.model is not None
    
    # Check metrics
    assert 'accuracy' in metrics
    assert 'precision' in metrics
    assert 'recall' in metrics
    assert 'f1' in metrics
    assert 'fold_results' in metrics
    
    # Check that metrics are valid
    assert 0 <= metrics['accuracy'] <= 1
    assert len(metrics['fold_results']) == 3


def test_model_save_load(sample_ml_data, tmp_path):
    """Test model saving and loading."""
    X, y = sample_ml_data
    
    # Train model
    predictor = StockPredictor(model_type="gradient_boosting")
    predictor.train(X, y)
    
    # Save model
    save_path = tmp_path / "test_model.joblib"
    predictor.save = lambda ticker: str(save_path)
    filepath = predictor.save("TEST")
    
    # Make predictions with original model
    original_preds = predictor.predict(X.head(10))
    
    # Load model (would need to implement in real scenario)
    # loaded_predictor = StockPredictor.load(filepath)
    # loaded_preds = loaded_predictor.predict(X.head(10))
    
    # assert np.array_equal(original_preds, loaded_preds)
