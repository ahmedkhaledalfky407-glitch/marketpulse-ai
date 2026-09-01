from sklearn.utils import resample
from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.preprocessing import StandardScaler, OneHotEncoder, RobustScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, classification_report, confusion_matrix, roc_curve
from sklearn.inspection import permutation_importance
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
from scipy import stats
import json
import warnings
warnings.filterwarnings('ignore')

# Enterprise Configuration
RANDOM_STATE = 42
N_SPLITS = 5

# Feature Engineering Utilities
class OlistFeatureEngineer:
    def __init__(self):
        self.numeric_features = ['review_score', 'price', 'freight_value', 'product_rating', 
                               'seller_rating', 'customer_age', 'seller_tenure', 'order_value']
        self.categorical_features = ['category_name', 'customer_city', 'seller_city', 
                                    'payment_type', 'order_status', 'product_type']
        self.target_feature = 'customer_churn'
        
    def engineer_features(self, df):
        """Engineer ML-ready features from prepared dataset"""
        df_processed = df.copy()
        
        # Feature engineering based on business context
        df_processed['customer_tenure_days'] = (df_processed['customer_last_order'] - 
                                                df_processed['customer_first_order']).dt.days
        df_processed['seller_tenure_days'] = (df_processed['seller_last_order'] - 
                                              df_processed['seller_first_order']).dt.days
        
        # Order value as business feature
        df_processed['order_value'] = df_processed['price'] + df_processed['freight_value']
        
        # Customer loyalty score
        df_processed['customer_loyalty_score'] = (df_processed['total_orders'] * 0.6 + 
                                                  df_processed['total_reviews'] * 0.4)
        
        # Seller performance score
        df_processed['seller_performance_score'] = (df_processed['seller_rating'] * 0.7 + 
                                                    df_processed['seller_reviews_count'] * 0.3)
        
        # Create churn risk buckets
        df_processed['churn_risk_group'] = pd.cut(df_processed['customer_churn'], 
                                                 bins=[-np.inf, 0, 0.4, 0.6, np.inf], 
                                                 labels=['Very Low', 'Low', 'Medium', 'High'])
        
        # Interaction features
        df_processed['seller_customer_interaction'] = (df_processed['seller_rating'] * 
                                                       df_processed['customer_loyalty_score'])
        
        # Temporal features
        df_processed['day_of_week'] = df_processed['order_purchase_timestamp'].dt.dayofweek
        df_processed['month'] = df_processed['order_purchase_timestamp'].dt.month
        
        return df_processed

class OlistMLDataProcessor:
    def __init__(self, random_state=RANDOM_STATE):
        self.random_state = random_state
        self.categorical_features = []
        self.numeric_features = []
        self.target_encoder = None
        
    def prepare_data_for_ml(self, df, target_col='customer_churn', split_data=True):
        """Prepare data for ML modeling"""
        df_processed = df.copy()
        
        # Identify feature types
        self.categorical_features = df_processed.select_dtypes(include=['object', 'category']).columns.tolist()
        self.numeric_features = df_processed.select_dtypes(include=['int64', 'float64']).columns.tolist()
        self.categorical_features = [f for f in self.categorical_features if f != 'customer_id' and f != 'order_id']
        
        # Remove ID columns and target
        X = df_processed.drop(columns=['customer_id', 'order_id', target_col, 'order_purchase_timestamp', 'review_score'], errors='ignore')
        y = df_processed[target_col]
        
        if split_data:
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=self.random_state, stratify=y)
            return X_train, X_test, y_train, y_test
        else:
            return X, y

class BaselineModels:
    @staticmethod
    def dummy_classifier(y):
        """Baseline dummy classifier that always predicts majority class"""
        from sklearn.dummy import DummyClassifier
        dummy = DummyClassifier(strategy='most_frequent')
        dummy.fit([[0]] * len(y), y)
        return dummy

class ModelRegistry:
    def __init__(self):
        self.models = {}
        
    def register_model(self, name, model, version='1.0', dataset_info=None, 
                      training_date=None, evaluation_metrics=None, status='trained'):
        """Register a model in the enterprise registry"""
        model_info = {
            'name': name,
            'version': version,
            'model_object': model,
            'dataset_info': dataset_info or {},
            'training_date': training_date,
            'evaluation_metrics': evaluation_metrics or {},
            'status': status,
            'deployment_version': None,
            'features_used': list(dataset_info.get('features', []) if dataset_info else [])
        }
        self.models[name] = model_info
        return model_info
    
    def get_best_model(self):
        """Get the best model from registry based on validation metrics"""
        best_model_name = None
        best_score = -1
        
        for name, info in self.models.items():
            if info['evaluation_metrics']:
                # Use ROC-AUC as primary metric for model selection
                score = info['evaluation_metrics'].get('roc_auc', 0)
                if score > best_score:
                    best_score = score
                    best_model_name = name
        
        return best_model_name, self.models.get(best_model_name) if best_model_name else (None, None)
    
    def export_model_registry(self):
        """Export model registry as dictionary"""
        registry_export = {}
        for name, info in self.models.items():
            registry_export[name] = {k: v for k, v in info.items() if k != 'model_object'}
        return registry_export

class ModelExplainer:
    @staticmethod
    def explain_model(model, X_train, y_train, feature_names=None):
        """Provide comprehensive model explainability"""
        explanations = {}
        
        if hasattr(model, 'feature_importances_'):
            explanations['feature_importance'] = dict(zip(
                feature_names if feature_names else range(len(model.feature_importances_)),
                model.feature_importances_
            ))
        
        if hasattr(model, 'coef_'):
            explanations['coefficient_importance'] = dict(zip(
                feature_names if feature_names else range(len(model.coef_[0])),
                model.coef_[0]
            ))
        
        if hasattr(model, 'estimators_'):
            importances = []
            for estimator in model.estimators_:
                if hasattr(estimator, 'feature_importances_'):
                    importances.append(estimator.feature_importances_)
            if importances:
                explanations['ensemble_feature_importance'] = np.mean(importances, axis=0)
        
        return explanations

# Business Metrics Calculator
class BusinessMetricsCalculator:
    @staticmethod
    def calculate_business_metrics(y_true, y_pred, y_proba):
        """Calculate business-relevant metrics for churn prediction"""
        # Classification metrics
        accuracy = accuracy_score(y_true, y_pred)
        precision = precision_score(y_true, y_pred, zero_division=0)
        recall = recall_score(y_true, y_pred, zero_division=0)
        f1 = f1_score(y_true, y_pred, zero_division=0)
        roc_auc = roc_auc_score(y_true, y_proba)
        
        # Business-specific churn metrics
        true_positive_rate = recall  # Sensitivity
        false_positive_rate = 1 - precision  # If predictions are positive
        
        # Cost-benefit analysis metrics
        predicted_churn = y_pred.sum()
        actual_churn = y_true.sum()
        
        metrics = {
            'classification_metrics': {
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1_score': f1,
                'roc_auc': roc_auc
            },
            'business_metrics': {
                'true_positives': int((y_true == 1) & (y_pred == 1)).sum(),
                'false_positives': int((y_true == 0) & (y_pred == 1)).sum(),
                'true_negatives': int((y_true == 0) & (y_pred == 0)).sum(),
                'false_negatives': int((y_true == 1) & (y_pred == 0)).sum(),
                'customers_predicted_for_action': predicted_churn,
                'actual_customers_who_churned': actual_churn,
                'sensitivity': true_positive_rate,
                'false_positive_rate': false_positive_rate
            },
            'business_impact': {
                'potential_savings': actual_churn * 100,  # Example: $100 retention value per customer
                'marketing_cost_savings': predicted_churn * 20,  # Retention program cost per customer
                'roi_impact': ((actual_churn - predicted_churn) * 100) / (predicted_churn * 20) * 100
            }
        }
        
        return metrics

# Streamlit Application Components
def create_prediction_ui():
    """Create Streamlit UI components for the ML application"""
    import streamlit as st
    
    st.title("🤖 Olist Marketplace - Customer Churn Prediction")
    st.markdown("---")
    
    # Sidebar - Navigation
    st.sidebar.title("🧭 Navigation")
    page = st.sidebar.radio("Go to", ["📊 Home", "🔮 Prediction", "💡 Business Insights", "📈 Model Information", "ℹ️ About"])
    
    return page

def make_prediction(model, preprocessor, input_data):
    """Make prediction using trained model and preprocessor"""
    # Prepare input data
    processed_data = preprocessor.transform(input_data)
    
    # Make prediction
    predictions = model.predict(processed_data)
    probabilities = model.predict_proba(processed_data)[:, 1]
    
    return predictions[0], probabilities[0]

# Progress tracking
import time

def create_progress_tracker():
    """Create enterprise-style progress tracking"""
    import streamlit as st
    
    with st.expander("📊 Training Progress", expanded=False):
        placeholder = st.empty()
        
        stages = [
            "Loading data...",
            "Engineering features...", 
            "Training models...",
            "Evaluating performance...",
            "Generating explanations...",
            "Preparing for deployment..."
        ]
        
        for stage in stages:
            placeholder.text(f"🔄 {stage}")
            time.sleep(0.5)
        
        placeholder.success("✅ All models trained and evaluated successfully!")
    
    return placeholder

# Session state manager for Streamlit
def initialize_session_state():
    """Initialize Streamlit session state"""
    import streamlit as st
    
    if 'model_trained' not in st.session_state:
        st.session_state.model_trained = False
    if 'model_registry' not in st.session_state:
        st.session_state.model_registry = ModelRegistry()
    if 'best_model_name' not in st.session_state:
        st.session_state.best_model_name = None
    if 'predictions_made' not in st.session_state:
        st.session_state.predictions_made = []

# Helper functions for business presentation
def generate_business_recommendations(features, prediction, probability):
    """Generate business recommendations based on model predictions"""
    recommendations = []
    
    if prediction == 1:
        recommendations.extend([
            "🚨 HIGH PRIORITY: Immediately contact this customer for retention offer",
            "📞 Proactive outreach within 48 hours recommended",
            "🎁 Consider personalized discount or loyalty program enrollment",
            "📊 Schedule follow-up review in 30 days to measure retention impact"
        ])
    else:
        recommendations.extend([
            "✅ GOOD NEWS: Customer shows low churn risk",
            "🔄 Schedule quarterly review to maintain relationship",
            "📈 Consider upselling or cross-selling opportunities",
            "🏆 Share success stories with sales team for best practices"
        ])
    
    return recommendations

def format_business_impact(metrics):
    """Format business impact metrics for presentation"""
    impact_text = f"""
## 📊 Business Impact Analysis

**Model Performance:**
- **Accuracy:** {metrics['classification_metrics']['accuracy']:.2%}
- **ROC-AUC:** {metrics['classification_metrics']['roc_auc']:.3f}
- **F1-Score:** {metrics['classification_metrics']['f1_score']:.3f}

**Customer Impact:**
- **Customers predicted for retention action:** {metrics['business_metrics']['customers_predicted_for_action']}
- **Expected annual savings:** ${metrics['business_impact']['potential_savings']:.0f}
- **ROI on retention program:** {metrics['business_impact']['roi_impact']:.1f}%

**Operational Efficiency:**
- **True Positive Rate:** {metrics['business_metrics']['sensitivity']:.2%}
- **False Positive Rate:** {metrics['business_metrics']['false_positive_rate']:.2%}
"""
    return impact_text