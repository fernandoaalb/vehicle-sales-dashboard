import pandas as pd
import plotly.express as px
import streamlit as st

car_data = pd.read_csv('vehicles_us.csv')

st.title('Vehicle Sales Dashboard')
st.write('Explore vehicle listings and price distributions.')

hist_checkbox = st.checkbox('Show price histogram')
if hist_checkbox:
    st.write('Creating a histogram of vehicle prices...')
    fig = px.histogram(car_data, x="price", range_x=[0, 100000])
    st.plotly_chart(fig, width="stretch")

scatter_checkbox = st.checkbox('Show scatter plot')
if scatter_checkbox:
    st.write('Creating a scatter plot for vehicle mileage and price...')
    fig = px.scatter(car_data, x='odometer', y='price')
    st.plotly_chart(fig, width="stretch")
