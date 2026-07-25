import streamlit as st
import pandas as pd
import preprocessor, helper

df = pd.read_csv("./Dataset/athlete_events.csv")
regions_df = pd.read_csv("./Dataset/noc_regions.csv")


df = preprocessor.preprocess(df, regions_df)
st.sidebar.title("Olympics Data Analysis")
user_menu = st.sidebar.radio(
    "Select an Option",
    (
        "Medal Tally",
        "Overall Analysis",
        "Country-wise Analysis",
        "Athlete wise Analysis",
    ),
)
st.dataframe(df)

if user_menu == "Medal Tally":
    st.sidebar.header("Medal Tally")
    years, country = helper.country_year_list(df)
    selected_year = st.sidebar.selectbox("Select Year", years)
    selected_country = st.sidebar.selectbox("Select Country", country)
    medal_tally = helper.medal_tally(df)
    st.dataframe(medal_tally)
