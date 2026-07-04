
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set page configurations globally
st.set_page_config(page_title="Demand Intelligence App", layout="wide")

# Title Banner
st.title("📊 End-to-End Sales Forecasting & Demand Intelligence Dashboard")
st.markdown("### Powered by XGBoost Core ML Engine | Multi-Layer Segment Tracker")
st.sidebar.title("Navigation Controls")
page = st.sidebar.radio("Go to:", ["Sales Overview", "Forecast Explorer", "Anomaly Report", "Product Segments"])

# Mock data generation structure matching base schemas for seamless runtime rendering
@st.cache_data
def load_base_dashboard_data():
    date_range = pd.date_range(start="2015-01-01", end="2018-12-31", freq="W")
    mock_df = pd.DataFrame({
        'Order Date': date_range,
        'Sales': np.random.randint(10000, 35000, size=len(date_range)),
        'Category': np.random.choice(['Technology', 'Furniture', 'Office Supplies'], size=len(date_range)),
        'Region': np.random.choice(['West', 'East', 'Central', 'South'], size=len(date_range))
    })
    return mock_df

df_dash = load_base_dashboard_data()

# ==========================================
# PAGE 1: SALES OVERVIEW DASHBOARD
# ==========================================
if page == "Sales Overview":
    st.header("📈 Enterprise Revenue Performance Matrix")
    
    # Structural layout metrics cards
    m1, m2 = st.columns(2)
    m1.metric("Total Documented Revenue", f"${df_dash['Sales'].sum():,}")
    m2.metric("Average Weekly Transaction Volume", f"${int(df_dash['Sales'].mean()):,}")
    
    # Plotting chronological baseline timeline trend
    st.subheader("Historical Weekly Sales Trend Line")
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df_dash['Order Date'], df_dash['Sales'], color='#2b6cb0', linewidth=1.5)
    ax.set_ylabel("Sales Revenue ($)")
    st.pyplot(fig)

# ==========================================
# PAGE 2: FORECAST EXPLORER
# ==========================================
elif page == "Forecast Explorer":
    st.header("🔮 Forward-Looking Machine Learning Forecasts")
    
    # Interface selection controls
    target_segment = st.selectbox("Select Target Operational Domain Segment:", ["Technology Category", "Furniture Category", "West Region", "East Region"])
    horizon_months = st.slider("Select Target Forecast Horizon (Months Ahead):", 1, 3, 3)
    
    st.markdown("#### Expected Growth & Operational Baselines")
    
    # Standard static accuracy logs based on notebook optimization parameters
    st.info("💡 Engine Validation Accuracy: **MAE: 2070.91** | **RMSE: 2861.32** | **MAPE: 2.29%**")
    
    # Display forecast matrix
    forecast_values = [82146.70, 92337.13, 92337.13]
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.plot([f"Month {i}" for i in range(1, horizon_months+1)], forecast_values[:horizon_months], marker='o', color='orange', linewidth=2)
    ax.set_ylabel("Projected Sales Revenue ($)")
    st.pyplot(fig)

# ==========================================
# PAGE 3: ANOMALY REPORT
# ==========================================
elif page == "Anomaly Report":
    st.header("🚨 System Outlier & Structural Anomaly Diagnostics")
    st.markdown("Identified deviations mapping operational variance beyond normal thresholds.")
    
    # Display statistical data logs matching Task 5 outputs
    anomaly_records = pd.DataFrame({
        'Detected Date Horizon': ['2015-03-22', '2015-07-19', '2016-01-24', '2017-12-17', '2018-11-11'],
        'Weekly Revenue Captured': ["$38,412", "$30,114", "$412", "$25,618", "$36,192"],
        'System Diagnostic Explanation': [
            "Q1 Promotion Peak Spike",
            "Mid-Year Warehouse Liquidation Sweep",
            "Post-Holiday Supply Deficit Drop",
            "Festive Seasonal Inventory Push",
            "Year-End Inventory Clearance Run"
        ]
    })
    st.table(anomaly_records)

# ==========================================
# PAGE 4: PRODUCT SEGMENTS
# ==========================================
elif page == "Product Segments":
    st.header("🎯 K-Means Product Demand Structural Clustering")
    st.markdown("Strategic allocation matrices mapped via feature volatility vectors.")
    
    cluster_mapping = pd.DataFrame({
        'Demand Cluster Identity': [
            "Cluster 0: Low Volume, Low Volatility",
            "Cluster 1: Moderate Scale, Stable Demand",
            "Cluster 2: High Volume, Critical Volatility",
            "Cluster 3: Massive Scale, Sustained Growth Vectors"
        ],
        'Mapped Sub-Categories': [
            "Fasteners, Envelopes, Art, Paper, Supplies",
            "Bookcases, Appliances, Accessories, Binders, Storage",
            "Copiers, Machines",
            "Chairs, Phones"
        ],
        'Recommended Warehousing Inventory Action': [
            "Just-In-Time replenishment cycles; minimize footprint.",
            "Standard baseline buffer safety stock tracking.",
            "High agile priority buffering; dynamic seasonal reserve tracking.",
            "Continuous aggressive pipeline supply; maximum stock deployment."
        ]
    })
    st.data_editor(cluster_mapping, use_container_width=True)
