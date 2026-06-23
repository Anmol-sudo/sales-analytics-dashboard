import streamlit as st
import pandas as pd

st.title("Sales Analytics Dashboard")

st.divider(width="stretch")

file = st.file_uploader(label="Upload CSV",type=["csv"])

if file is not None:
    try:
        df = pd.read_csv(file)
    except Exception as e:
        st.error(f"Error loading file: {e}")
        st.stop()
    
    st.divider()
    st.header("Loaded DataFrame")

    if st.checkbox("Show full dataframe"):
        st.dataframe(df)
    else:
        st.subheader("First 10 rows")
        st.table(df.head())
    
    st.divider()

    col1,col2 = st.columns(2)

    with col1:
        st.metric("Total Revenue",df["Revenue"].sum())
    with col2:
        st.metric("Total Orders",len(df["Order_ID"]))

    col3,col4 = st.columns(2)
    with col3:
        st.metric("Avg Order Value",df["Revenue"].mean())
    with col4:
        st.metric("Top Product",df.groupby('Product')["Revenue"].sum().idxmax())
    st.divider()

    st.header("Daily Revenue Trend")
    daily_revenue = (
        df.groupby("Date")["Revenue"]
            .sum()
            .reset_index()
    )
    st.line_chart(data=daily_revenue,x="Date",y="Revenue",x_label="Date",y_label="Revenue")
        
    st.header("Revenue by Category")
    category_revenue= (
        df.groupby("Category")["Revenue"]
            .sum()
            .reset_index()
    )
    st.bar_chart(data=category_revenue,x="Category",y="Revenue",x_label="Category",y_label="Revenue")

    st.header("Top 10 Products")
    top_products = (
    df.groupby("Product")["Revenue"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .reset_index()
    )

    st.bar_chart(
        data=top_products,
        x="Product",
        y="Revenue"
    )
    st.divider()
    st.header("Sales Data")

    if st.checkbox("Show Raw Data"):
        st.dataframe(df)