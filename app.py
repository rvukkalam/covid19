import streamlit as st
import pandas as pd
import requests
import plotly.express as px


st.set_page_config(page_title="COVID-19 Dashboard", layout="wide")
@st.cache_data(ttl=3600)
def load():
    return pd.DataFrame(requests.get("https://disease.sh/v3/covid-19/countries").json())

data = load()
st.title("COVID-19 Dashboard")
st.sidebar.title("COVID-19 Dashboard")
a= st.sidebar.markdown("This dashboard provides up-to-date information on COVID-19 cases worldwide. Data is sourced from [disease.sh](https://disease.sh/).")   
b= st.sidebar.markdown("Choose a country to view detailed statistics and visualizations.")
country = st.sidebar.selectbox("Select a country", data['country'].unique(), index=0)
country_data = data[data['country'] == country].iloc[0]

st.metric("Total Cases", f"{country_data['cases']:,}")
st.metric("Total Deaths", f"{country_data['deaths']:,}")
st.metric("Total Recovered", f"{country_data['recovered']:,}")
st.metric("Active Cases", f"{country_data['active']:,}")

fig = px.bar(data, x='country', y='cases', title='COVID-19 Cases by Country', labels={'cases':'Total Cases', 'country':'Country'})
st.plotly_chart(fig, use_container_width=True)

fig2 = px.pie(data, names='country', values='deaths', title='COVID-19 Deaths Distribution by Country')
st.plotly_chart(fig2, use_container_width=True)
st.markdown("Data Source: [disease.sh](https://disease.sh/)")

fig3 = px.scatter(data, x='cases', y='deaths', size='population', color='continent',
                  hover_name='country', log_x=True, size_max=60,
                  title='COVID-19 Cases vs Deaths by Country')
st.plotly_chart(fig3, use_container_width=True)
st.markdown("Data Source: [disease.sh](https://disease.sh/)")

fig4 = px.bar(data.sort_values('recovered', ascending=False).head(10), x='country', y='recovered',
              title='Top 10 Countries by Recovered Cases', labels={'recovered':'Total Recovered', 'country':'Country'})
st.plotly_chart(fig4, use_container_width=True)
st.markdown("Data Source: [disease.sh](https://disease.sh/)")
st.sidebar.markdown("Developed by Rajeev Vukkalam")
