import streamlit as st
import pandas as pd
import time

# 1. Page Configuration
st.set_page_config(
    page_title="AI Data & Text Studio",
    page_icon="⚡",
    layout="wide"
)

# 2. Sidebar Navigation & Controls
st.sidebar.title("🛠️ Control Panel")
app_mode = st.sidebar.selectbox(
    "Choose a Tool Mode",
    ["Dashboard Overview", "Text Analyzer Studio", "CSV Data Visualizer"]
)

st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip:** Streamlit runs live Python scripts in your browser interactively!")

# -------------------------------------------------------------
# MODE 1: Dashboard Overview
# -------------------------------------------------------------
if app_mode == "Dashboard Overview":
    st.title("⚡ Welcome to Your Streamlit AI Studio")
    st.markdown("""
    Streamlit is an open-source Python framework designed for machine learning and data science engineers to build interactive web apps with minimal effort.
    """)

    # Metrics Row
    col1, col2, col3 = st.columns(3)
    col1.metric("Active Users", "1,240", "+12%")
    col2.metric("Processing Speed", "0.4s", "-0.1s")
    col3.metric("System Status", "Online 🟢", "100%")

    st.markdown("### 🚀 What Can You Do With This App?")
    st.markdown("""
    * **Analyze Text Instantly:** Count words, characters, and estimate reading time.
    * **Visualize Data Tables:** Upload CSV/Excel spreadsheets and render dynamic charts automatically.
    * **Build Rapid Prototypes:** Transform standard Python scripts into web tools for clients or users.
    """)

# -------------------------------------------------------------
# MODE 2: Text Analyzer Studio
# -------------------------------------------------------------
elif app_mode == "Text Analyzer Studio":
    st.title("📝 Interactive Text Analyzer Studio")
    st.write("Type or paste any text below to analyze its structure instantly.")

    user_text = st.text_area("Enter your text here:", height=150, placeholder="Type something...")

    if st.button("Analyze Text", type="primary"):
        if user_text.strip():
            with st.spinner("Analyzing text metrics..."):
                time.sleep(0.6) # Simulated processing delay
            
            words = len(user_text.split())
            chars = len(user_text)
            sentences = user_text.count('.') + user_text.count('!') + user_text.count('?')
            reading_time = round(words / 200, 2) # Average reading speed 200 wpm

            st.success("Analysis Complete!")
            
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Words", words)
            c2.metric("Characters", chars)
            c3.metric("Sentences", max(sentences, 1))
            c4.metric("Est. Read Time", f"{reading_time} min")
        else:
            st.warning("Please enter some text before clicking analyze.")

# -------------------------------------------------------------
# MODE 3: CSV Data Visualizer
# -------------------------------------------------------------
elif app_mode == "CSV Data Visualizer":
    st.title("📊 CSV Data & Spreadsheet Visualizer")
    st.write("Upload a spreadsheet file to instantly view data frames and render graphs.")

    uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        
        st.subheader("📋 Raw Data Preview")
        st.dataframe(df.head(10))

        st.subheader("📈 Quick Data Summary")
        st.write(df.describe())

        # Check if numeric columns exist for plotting
        numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
        if numeric_cols:
            st.subheader("📉 Instant Line Graph")
            selected_col = st.selectbox("Select numeric column to plot:", numeric_cols)
            st.line_chart(df[selected_col])
    else:
        st.info("ℹ️ Upload a sample CSV dataset to test dynamic charting.")