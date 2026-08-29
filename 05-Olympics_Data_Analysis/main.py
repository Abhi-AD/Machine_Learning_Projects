import streamlit as st
import pandas as pd
import preprocessor, helper
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff

df = pd.read_csv("./Dataset/athlete_events.csv")
regions_df = pd.read_csv("./Dataset/noc_regions.csv")


df = preprocessor.preprocess(df, regions_df)
st.sidebar.title("Olympics Data Analysis")
st.sidebar.image(
    "https://i.guim.co.uk/img/static/sys-images/Guardian/Pix/pictures/2012/6/25/1340621219868/Olympic-data-008.jpg?width=465&dpr=1&s=none&crop=none",
    width=250,
)
user_menu = st.sidebar.radio(
    "Select an Option",
    (
        "Medal Tally",
        "Overall Analysis",
        "Country-wise Analysis",
        "Athlete wise Analysis",
    ),
)

if user_menu == "Medal Tally":
    st.sidebar.header("Medal Tally")
    years, country = helper.country_year_list(df)
    selected_year = st.sidebar.selectbox("Select Year", years)
    selected_country = st.sidebar.selectbox("Select Country", country)
    medal_tally = helper.fetch_model_tally(df, selected_year, selected_country)
    if selected_year == "Overall" and selected_country == "Overall":
        st.title("Overall Tally")
    elif selected_country == "Overall":
        st.title(f"Medal Tally in {selected_year} Olympics")
    elif selected_year == "Overall":
        st.title(f"{selected_country} overall performance")
    else:
        st.title(f"{selected_country} performance in {selected_year} Olympics")
    st.table(medal_tally)

if user_menu == "Overall Analysis":
    editions = df["Year"].unique().shape[0] - 1
    cities = df["City"].unique().shape[0]
    sports = df["Sport"].unique().shape[0]
    events = df["Event"].unique().shape[0]
    athletes = df["Name"].unique().shape[0]
    regions = df["region"].unique().shape[0]

    st.title("Top Statistics")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("Editions")
        st.text(editions)
    with col2:
        st.subheader("Hosts")
        st.text(cities)
    with col3:
        st.subheader("Sports")
        st.text(sports)
    col4, col5, col6 = st.columns(3)
    with col4:
        st.subheader("Events")
        st.text(events)
    with col5:
        st.subheader("Athletes")
        st.text(athletes)
    with col6:
        st.subheader("Countries")
        st.text(regions)

    nations_over_time = helper.data_over_time(df, "region")
    fig = px.line(
        nations_over_time,
        x="Year",
        y="region",
        labels={"Year": "Olympic Year", "region": "Number of Participating Nations"},
    )
    st.title("Participating Nations over the year")
    st.plotly_chart(fig)
    event_over_time = helper.data_over_time(df, "Event")
    fig = px.line(
        event_over_time,
        x="Year",
        y="Event",
        labels={"Year": "Olympic Year", "Event": "Number of Events"},
    )
    st.title("Event over the year")
    st.plotly_chart(fig)
    athletes_over_time = helper.data_over_time(df, "Name")
    fig = px.line(
        athletes_over_time,
        x="Year",
        y="Name",
        labels={"Year": "Olympic Year", "Name": "Number of Athletes"},
    )
    st.title("Name over the year")
    st.plotly_chart(fig)

    st.title("No. of Events over time(Every Sport)")
    fig, ax = plt.subplots(figsize=(20, 20))
    x = df.drop_duplicates(["Year", "Sport", "Event"])
    ax = sns.heatmap(
        x.pivot_table(index="Sport", columns="Year", values="Event", aggfunc="count")
        .fillna(0)
        .astype("int"),
        annot=True,
    )
    st.pyplot(fig)

    st.title("Most successful Athletes")
    sport_list = df["Sport"].unique().tolist()
    sport_list.sort()
    sport_list.insert(0, "Overall")
    selected_sport = st.selectbox("Select a Sport", sport_list)
    x = helper.most_successful(df, selected_sport)
    st.table(x)

if user_menu == "Country-wise Analysis":
    st.sidebar.title("Country-wise Analysis")
    country_list = df["region"].dropna().unique().tolist()
    country_list.sort()
    selected_country = st.sidebar.selectbox("Select Country", country_list)
    country_df = helper.yearwise_medal_tally(df, selected_country)
    fig = px.line(
        country_df,
        x="Year",
        y="Medal",
        labels={"Year": "Olympic Year", "Medal": "Number of Medal"},
    )
    st.title(f"{selected_country}   Medal over the year")
    st.plotly_chart(fig)

    st.title(f"{selected_country}   Excels in the following sports")
    pt = helper.country_event_heatmap(df, selected_country)
    if pt.empty:
        st.error(f"No medal data found for {selected_country}")
    else:
        fig, ax = plt.subplots(figsize=(20, 20))
        ax = sns.heatmap(
            pt,
            annot=True,
        )
        st.pyplot(fig)

    st.title(f"Top 10 athletes of {selected_country}")
    top10_df = helper.most_successful_countrywise(df, selected_country)
    st.table(top10_df)

if user_menu == "Athlete wise Analysis":
    athlete_df = df.drop_duplicates(subset=["Name", "region"])
    x1 = athlete_df["Age"].dropna()
    x2 = athlete_df[athlete_df["Medal"] == "Gold"]["Age"].dropna()
    x3 = athlete_df[athlete_df["Medal"] == "Silver"]["Age"].dropna()
    x4 = athlete_df[athlete_df["Medal"] == "Bronze"]["Age"].dropna()

    fig = ff.create_distplot(
        [x1, x2, x3, x4],
        ["Overall Age", "Gold Medalist", "Silver Medalist", "Bronze Medalist"],
        show_hist=False,
        show_rug=False,
    )
    fig.update_layout(autosize=False, width=1000, height=600)
    st.title("Distribution of Age")
    st.plotly_chart(fig)

    famous_sports = df["Sport"].unique().tolist()
    x = []
    name = []
    for sport in famous_sports:
        temp_df = athlete_df[athlete_df["Sport"] == sport]
        age_data = temp_df[temp_df["Medal"] == "Gold"]["Age"].dropna()
        if len(age_data) > 1 and age_data.nunique() > 1:
            x.append(age_data)
            name.append(sport)
    fig = ff.create_distplot(x, name, show_hist=False, show_rug=False)
    fig.update_layout(autosize=False, width=1000, height=600)
    st.title("Distribution of Age wrt Sports(Gold Medalist)")
    st.plotly_chart(fig)

    st.title("Height Vs Weight")
    sport_list = df["Sport"].unique().tolist()
    sport_list.sort()
    sport_list.insert(0, "Overall")
    selected_sport = st.selectbox("Select a Sport", sport_list)
    temp_df = helper.weight_v_height(df, selected_sport)
    fig, ax = plt.subplots()
    ax = sns.scatterplot(
        data=temp_df,
        x="Weight",
        y="Height",
        hue=temp_df["Medal"],
        style=temp_df["Sex"],
        s=100,
    )
    st.pyplot(fig)

    st.title("Men Vs Women Participation Over the Years")
    final = helper.men_vs_women(df)
    fig = px.line(final, x="Year", y=["Male", "Female"])
    st.plotly_chart(fig)
