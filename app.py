#import the neede modules
import pandas as pd
import streamlit as st
import numpy as np
import calendar 
print('I am here')
# set up the page
st.set_page_config(page_title="Simple Sales Dashboard",page_icon="❤️")
st.title("Simple Sales Dashboard")
# load the dataset
data = pd.read_csv("sample_data2.csv")
st.write(data)

#sort the months chronologically
month_order = list(calendar.month_abbr)[1:7]
data['Month_name']=pd.Categorical(data['Month_name'],categories=month_order,ordered=True)
data=data.sort_values('Month_name')
st.title('Monthly Data Overview')
st.dataframe(data)

#sidebar filther
region_options=['ALL'] + list(data['Region'].unique())
month_option=['ALL'] + month_order
region = st.sidebar.selectbox("select Region",region_options)
month = st.sidebar.selectbox("select Monthh",month_option)

#filther the data
data_filthered=data.copy()
if region != 'ALL':
    data_filthered=data_filthered[data_filthered['Region']==region]
if month!= 'ALL':
    data_filthered = data_filthered[data_filthered['Month_name']==month]

    #KPIs
total_sales = data_filthered['Sales'].sum()
st.metric(label="Total Sales",value=f"${total_sales:,.2f}")

#chart 1
st.write('### Sales by Product Category')
chart1_data =data_filthered.groupby('Product_category')['Sales'].sum()
st.bar_chart(chart1_data)

# chart 2-line chart
st.write('### Sales Trend Over Time')
chart2_data= data_filthered.groupby('Month_name')['Sales'].sum()

st.line_chart(chart2_data)