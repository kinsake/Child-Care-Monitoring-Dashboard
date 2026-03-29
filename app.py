import streamlit as st
from analysis import load_data

# page setup
st.set_page_config(page_title="Child Care Dashboard", layout="wide")

# load data
df = load_data()

# check data
if df is None:
    st.error("Data not loaded")
    st.stop()

# title
st.title("📊 Child Care Monitoring Dashboard")

# KPIs
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Load", int(df['Total_Load'].iloc[-1]))
col2.metric("Avg Net Intake", round(df['Net_Intake'].mean(), 2))
col3.metric("Max Load", int(df['Total_Load'].max()))
col4.metric("Min Load", int(df['Total_Load'].min()))

# sidebar filter
st.sidebar.header("Filter")

start_date = st.sidebar.date_input("Start Date", df.index.min())
end_date = st.sidebar.date_input("End Date", df.index.max())

filtered_df = df.loc[start_date:end_date]

# charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("Total Load")
    st.line_chart(filtered_df['Total_Load'])

with col2:
    st.subheader("Net Intake")
    st.line_chart(filtered_df['Net_Intake'])

# rolling trends
st.subheader("Rolling Trends")
st.line_chart(filtered_df[['Rolling_7', 'Rolling_14']])

# data preview
st.subheader("Data Preview")
st.dataframe(filtered_df.tail(10))

# insights
st.subheader("Insights")
st.write("""
- Positive Net Intake → Pressure  
- Negative Net Intake → Relief  
- Increasing Load → Stress  
- Rolling Avg → Trend
""")