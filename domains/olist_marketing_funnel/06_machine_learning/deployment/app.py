import json
from pathlib import Path
import pandas as pd
import streamlit as st
import joblib

# Paths
BASE_DIR = Path(__file__).resolve().parent
ARTIFACTS_DIR = BASE_DIR.parent / "artifacts"
MODEL_PATH = ARTIFACTS_DIR / "conversion_pipeline.joblib"
METRICS_PATH = ARTIFACTS_DIR / "metrics_report.json"

st.set_page_config(page_title="Marketing Funnel Predictor", page_icon="🎯", layout="wide")

# Custom CSS for enterprise look
st.markdown("""
<style>
    .kpi-box {
        background-color: #f8f9fa;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #2E86AB;
        margin-bottom: 20px;
    }
    .kpi-title {
        font-size: 14px;
        color: #6c757d;
        text-transform: uppercase;
        margin-bottom: 5px;
    }
    .kpi-value {
        font-size: 28px;
        font-weight: bold;
        color: #212529;
    }
    .high-risk { border-left-color: #E74C3C; }
    .medium-risk { border-left-color: #F18F01; }
    .low-risk { border-left-color: #2ECC71; }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_artifacts():
    if not MODEL_PATH.exists() or not METRICS_PATH.exists():
        return None, None
    model = joblib.load(MODEL_PATH)
    with open(METRICS_PATH, 'r') as f:
        metrics = json.load(f)
    return model, metrics

def render_kpi(title, value, risk_level="neutral"):
    border_class = ""
    if risk_level == "high": border_class = "high-risk"
    elif risk_level == "medium": border_class = "medium-risk"
    elif risk_level == "low": border_class = "low-risk"
    
    st.markdown(f"""
    <div class="kpi-box {border_class}">
        <div class="kpi-title">{title}</div>
        <div class="kpi-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)

def main():
    st.title("🎯 Olist Lead Conversion Predictor")
    st.markdown("Predict the probability of a Marketing Qualified Lead (MQL) converting into a closed deal based on their first point of contact.")

    model, metrics = load_artifacts()
    if model is None:
        st.error("Model artifacts not found! Please run the Phase 06 notebook first.")
        return

    threshold = metrics.get('operating_threshold', 0.5)
    
    st.sidebar.header("Lead Information")
    
    # Inputs
    origin = st.sidebar.selectbox("Origin", ['social', 'paid_search', 'organic_search', 'email', 'referral', 'direct_traffic', 'display', 'other_publicities', 'other', 'unknown'])
    channel_name = st.sidebar.selectbox("Channel Name", ['Social', 'Paid Search', 'Organic Search', 'Email', 'Referral', 'Direct Traffic', 'Display', 'Other Publicities', 'Other', 'Unknown'])
    landing_page_id = st.sidebar.text_input("Landing Page ID (Optional)", "b76ef37428e6799c421989521c0e5077")
    
    st.sidebar.subheader("Temporal Data")
    contact_year = st.sidebar.selectbox("Contact Year", ['2017', '2018'])
    contact_month = st.sidebar.slider("Contact Month", 1, 12, 5)
    contact_quarter = (contact_month - 1) // 3 + 1
    contact_dayofweek = st.sidebar.slider("Day of Week (0=Mon, 6=Sun)", 0, 6, 2)
    contact_weekend = 1 if contact_dayofweek >= 5 else 0
    has_declared_revenue = st.sidebar.checkbox("Has Declared Revenue", value=False)
    
    # Create dataframe
    input_data = pd.DataFrame([{
        'origin': origin,
        'channel_name': channel_name,
        'landing_page_id': landing_page_id,
        'contact_year': str(contact_year),
        'contact_month': str(contact_month),
        'contact_quarter': str(contact_quarter),
        'contact_dayofweek': str(contact_dayofweek),
        'contact_weekend': str(contact_weekend),
        'has_declared_revenue': '1' if has_declared_revenue else '0'
    }])
    
    col1, col2, col3 = st.columns(3)
    
    if st.sidebar.button("Predict Conversion", type="primary", use_container_width=True):
        # Predict
        prob = model.predict_proba(input_data)[0][1]
        is_converted = int(prob >= threshold)
        
        with col1:
            render_kpi("Conversion Probability", f"{prob:.1%}", "high" if is_converted else "low")
        with col2:
            render_kpi("Recommendation", "Contact Immediately" if is_converted else "Low Priority", "high" if is_converted else "low")
        with col3:
            render_kpi("Operating Threshold", f"{threshold:.1%}")
            
        st.markdown("### Input Summary")
        st.dataframe(input_data, use_container_width=True)
    else:
        st.info("Enter lead details in the sidebar and click 'Predict Conversion'.")

if __name__ == "__main__":
    main()
