import streamlit as st
import pandas as pd
import os
from utils.data_handler import DataHandler

# Configure page
st.set_page_config(
    page_title="Data Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'data_handler' not in st.session_state:
    st.session_state.data_handler = DataHandler()

if 'uploaded_data' not in st.session_state:
    st.session_state.uploaded_data = None

if 'dashboards' not in st.session_state:
    st.session_state.dashboards = {}

if 'current_dashboard' not in st.session_state:
    st.session_state.current_dashboard = None

def main():
    st.title("📊 Data Analytics Dashboard")
    st.markdown("### Welcome to your comprehensive data analytics tool")
    
    st.markdown("""
    This application provides powerful data analytics capabilities:
    
    - **📈 Data Upload**: Upload CSV files for analysis
    - **🎯 Dashboard Builder**: Create interactive dashboards with drag-and-drop components
    - **🤖 AI Chat**: Ask questions about your data in natural language
    - **📊 Reports**: Generate custom reports and export them
    """)
    
    # Sidebar for data upload
    with st.sidebar:
        st.header("📁 Data Upload")
        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type="csv",
            help="Upload your CSV file to start analyzing data"
        )
        
        if uploaded_file is not None:
            try:
                # Load data
                data = pd.read_csv(uploaded_file)
                st.session_state.uploaded_data = data
                st.session_state.data_handler.set_data(data)
                
                st.success(f"✅ Data loaded successfully!")
                st.info(f"Shape: {data.shape[0]} rows × {data.shape[1]} columns")
                
                # Show data preview
                st.subheader("📋 Data Preview")
                st.dataframe(data.head(), use_container_width=True)
                
                # Show data info
                st.subheader("ℹ️ Data Info")
                buffer = []
                for col in data.columns:
                    dtype = str(data[col].dtype)
                    null_count = data[col].isnull().sum()
                    buffer.append(f"**{col}**: {dtype} ({null_count} nulls)")
                
                st.markdown("\n".join(buffer))
                
            except Exception as e:
                st.error(f"❌ Error loading data: {str(e)}")
    
    # Main content area
    if st.session_state.uploaded_data is not None:
        st.success("🎉 Data is ready! Use the navigation menu to explore different features.")
        
        # Quick stats
        data = st.session_state.uploaded_data
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Rows", f"{data.shape[0]:,}")
        
        with col2:
            st.metric("Total Columns", f"{data.shape[1]:,}")
        
        with col3:
            numeric_cols = data.select_dtypes(include=['number']).shape[1]
            st.metric("Numeric Columns", numeric_cols)
        
        with col4:
            missing_values = data.isnull().sum().sum()
            st.metric("Missing Values", f"{missing_values:,}")
        
        # Recent activity
        st.subheader("🚀 Get Started")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📊 Build Dashboard", use_container_width=True):
                st.switch_page("pages/1_📊_Dashboard_Builder.py")
        
        with col2:
            if st.button("🤖 Chat with Data", use_container_width=True):
                st.switch_page("pages/2_🤖_AI_Chat.py")
        
        with col3:
            if st.button("📈 Generate Reports", use_container_width=True):
                st.switch_page("pages/3_📈_Reports.py")
    
    else:
        st.info("👆 Please upload a CSV file using the sidebar to get started.")
        
        # Show sample data format
        st.subheader("📋 Expected Data Format")
        st.markdown("""
        Your CSV file should have:
        - Column headers in the first row
        - Consistent data types in each column
        - Properly formatted dates (if any)
        
        Example format:
        """)
        
        sample_data = pd.DataFrame({
            'Date': ['2024-01-01', '2024-01-02', '2024-01-03'],
            'Sales': [1000, 1200, 900],
            'Region': ['North', 'South', 'East'],
            'Product': ['A', 'B', 'A']
        })
        
        st.dataframe(sample_data, use_container_width=True)

if __name__ == "__main__":
    main()
