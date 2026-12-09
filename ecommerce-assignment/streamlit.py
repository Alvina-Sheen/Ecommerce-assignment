
# -------------------------
# 1. IMPORT MODULES
# -------------------------

import streamlit as st
import pandas as pd
from snowflake.snowpark.context import get_active_session
session = get_active_session()

# -------------------------
# 2. LOAD DATA
# -------------------------
df = session.table("ASSIGN.PUBLIC.CUSTOMERDATA").to_pandas()

# -------------------------
# 3. DATA CLEANING
# -------------------------

textcols = ['GENDER', 'COUNTRY', 'CITY', 'SIGNUP_QUARTER']

for i in textcols:
    df[i] = df[i].astype("string").str.strip()

df['GENDER'] = df['GENDER'].str.title()
df['COUNTRY'] = df['COUNTRY'].str.title()
df['CITY'] = df['CITY'].str.title()
df['SIGNUP_QUARTER'] = df['SIGNUP_QUARTER'].str.upper()

df = df.drop_duplicates()


# -------------------------
# 4. KPIs / SUMMARY
# -------------------------

Total_Customers = len(df)
Avg_Order_Value = round(df['AVERAGE_ORDER_VALUE'].mean(), 2)
Avg_Lifetime_Value = round(df['LIFETIME_VALUE'].mean(), 2)
Avg_Purchases = round(df['TOTAL_PURCHASES'].mean(), 2)
Unique_Countries = df['COUNTRY'].nunique()
Avg_Cart_Abandonment = round(df['CART_ABANDONMENT_RATE'].mean(), 2)


# -------------------------
# 5. FINDINGS
# -------------------------

result1 = df.groupby('COUNTRY') \
    .agg(Total_Customers=('COUNTRY', 'count')) \
    .sort_values('Total_Customers', ascending=False)

result2 = df.groupby('COUNTRY') \
    .agg(Avg_Lifetime_Value=('LIFETIME_VALUE', 'mean')) \
    .sort_values('Avg_Lifetime_Value', ascending=False)

result3 = df.groupby('GENDER') \
    .agg(Avg_Order_Value=('AVERAGE_ORDER_VALUE', 'mean'))

result4 = df.groupby('COUNTRY') \
    .agg(Total_Purchases=('TOTAL_PURCHASES', 'sum')) \
    .sort_values('Total_Purchases', ascending=False)

result5 = df.groupby('COUNTRY') \
    .agg(Avg_Discount_Usage=('DISCOUNT_USAGE_RATE', 'mean')) \
    .sort_values('Avg_Discount_Usage', ascending=False)

result6 = df.groupby('GENDER') \
    .agg(Avg_Reviews=('PRODUCT_REVIEWS_WRITTEN', 'mean'))


# -------------------------
# 6. HEADERS IN STREAMLIT
# -------------------------

st.title("WELCOME TO E-COMMERCE CUSTOMER ANALYTICS")


# -------------------------
# 7. DISPLAY KPIs
# -------------------------

st.header("KPI SUMMARY")

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", Total_Customers)
col2.metric("Average Order Value", Avg_Order_Value)
col3.metric("Average Lifetime Value", Avg_Lifetime_Value)

col4, col5, col6 = st.columns(3)

col4.metric("Average Purchases", Avg_Purchases)
col5.metric("Unique Countries", Unique_Countries)
col6.metric("Cart Abandonment", Avg_Cart_Abandonment)


# -------------------------
# 8. DISPLAY FINDINGS
# -------------------------

st.header("CUSTOMER INSIGHTS")

st.subheader("Customers by Country")
st.bar_chart(result1)

st.subheader("Average Lifetime Value by Country")
st.bar_chart(result2)

st.subheader("Average Order Value by Gender")
st.bar_chart(result3)

st.subheader("Total Purchases by Country")
st.bar_chart(result4)

st.subheader("Discount Usage by Country")
st.bar_chart(result5)

st.subheader("Product Reviews by Gender")
st.bar_chart(result6)


# -------------------------
# 9. DISPLAY DATA
# -------------------------

st.header("CUSTOMER DATA")
st.dataframe(df.head(20))
