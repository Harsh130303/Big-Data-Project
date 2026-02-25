import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# Set page config
st.set_page_config(page_title="E-Commerce Interactive Insight", layout="wide", page_icon="📊")

# Custom CSS for premium look
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("📊 Interactive E-Commerce Intelligence")
st.markdown("---")

# --- Interactive Sidebar ---
st.sidebar.image("https://www.gstatic.com/images/branding/product/2x/spark_64dp.png", width=50)
st.sidebar.title("Search & Filter")

@st.cache_data
def load_data():
    # Attempt to load the summary first for speed
    if os.path.exists("summary_funnel.csv"):
        summary = pd.read_csv("summary_funnel.csv")
        return summary
    return None

summary_df = load_data()

if summary_df is None:
    st.error("⚠️ Data not found! Please run 'python main.py' first to process the Big Data.")
    st.stop()

# --- INTERACTIVE FEATURE 1: Search for a Product ---
st.sidebar.subheader("🔍 Product Investigation")
search_id = st.sidebar.text_input("Enter Product ID (e.g., 187946)", "")

# --- INTERACTIVE FEATURE 2: Stage Filter ---
st.sidebar.subheader("🎯 Journey Stage")
stages = st.sidebar.multiselect("Stages to Analyze", 
                                options=summary_df['event'].unique(), 
                                default=summary_df['event'].unique())

# --- Dashboard Layout ---
col1, col2, col3 = st.columns([1, 1, 1])

# High-Level Stats (Dynamic based on stages)
with col1:
    v_val = summary_df[summary_df['event'] == 'view']['unique_visitors'].iloc[0]
    st.metric("Total Unique Visitors", f"{v_val:,}")

with col2:
    if 'addtocart' in stages:
        c_val = summary_df[summary_df['event'] == 'addtocart']['unique_visitors'].iloc[0]
        st.metric("Shopping Intent (Cart)", f"{c_val:,}", f"{(c_val/v_val)*100:.1f}% rate")
    else:
        st.metric("Shopping Intent", "Filtered")

with col3:
    if 'transaction' in stages:
        t_val = summary_df[summary_df['event'] == 'transaction']['unique_visitors'].iloc[0]
        st.metric("Actual Sales", f"{t_val:,}", f"{(t_val/v_val)*100:.1f}% ROI")
    else:
        st.metric("Actual Sales", "Filtered")

st.markdown("### User Journey Visualization")

row2_1, row2_2 = st.columns([2, 1])

with row2_1:
    # --- INTERACTIVE CHART 1: The Funnel ---
    st.write("#### 🎯 How many users make it to the end?")
    fig = go.Figure(go.Funnel(
        y = summary_df[summary_df['event'].isin(stages)]['event'],
        x = summary_df[summary_df['event'].isin(stages)]['unique_visitors'],
        textinfo = "value+percent initial",
        marker = {"color": ["#636EFA", "#EF553B", "#00CC96"]}
    ))
    st.plotly_chart(fig, use_container_width=True)

with row2_2:
    # --- INTERACTIVE CHART 2: Traffic Mix ---
    st.write("#### 📊 Event Share")
    fig_pie = px.pie(summary_df[summary_df['event'].isin(stages)], 
                     values='unique_visitors', names='event', 
                     hole=0.5, color_discrete_sequence=px.colors.qualitative.Pastel)
    st.plotly_chart(fig_pie, use_container_width=True)

# --- INTERACTIVE FEATURE 3: Product Analysis ---
if search_id:
    st.divider()
    st.header(f"📉 Deep Dive: Product #{search_id}")
    st.info(f"In a production environment, this would call a Spark query to find trends for ID {search_id}.")
    # Mock some product data for the demo based on the search
    st.write("Simulated Performance for this item:")
    p_col1, p_col2 = st.columns(2)
    p_col1.metric("Lifetime Views", "3,410")
    p_col2.metric("Conversion Rate", "1.2%")

st.divider()
st.caption("🚀 Powered by Apache Spark & Streamlit | Project: E-Commerce User Behavior Analysis")
