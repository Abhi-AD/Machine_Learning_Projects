import streamlit as st
import pickle, requests, os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")


def fetch_poster(movie_id):
    response = requests.get(
        f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-Us"
    )
    data = response.json()
    return f"https://image.tmdb.org/t/p/w500{data["poster_path"]}"


def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[
        1:6
    ]
    recommended_movie = []
    recommended_movie_posters = []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie.append(movies.iloc[i[0]].title)
        recommended_movie_posters.append(fetch_poster(movie_id))
    return recommended_movie, recommended_movie_posters


movie_dict = pickle.load(open("movies.pkl", "rb"))
movies = pd.DataFrame(movie_dict)


similarity = pickle.load(open("similarity.pkl", "rb"))

st.title("Movie Recommended System")

selected_movie_name = st.selectbox(
    "How would you like to be contacted?", movies["title"].values
)

if st.button("Recommend"):
    names, poster = recommend(selected_movie_name)

    cols = st.columns(5)
    for i, col in enumerate(cols):
        with col:
            st.text(names[i])
            st.image(poster[i])
