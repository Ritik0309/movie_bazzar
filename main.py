import streamlit as st
import pickle
import pandas as pd
import requests
import time
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry


st.image("img.png")
st.markdown(
    "<h3 style='color:#006400;'>Recommendations</h3>",
    unsafe_allow_html=True
)

st.caption("Moviebazzar helps you find movies you will like. Moviebazzar recommends other movies for you to watch, based on the content that ypu liked ")
st.image("secondphoto.jpg")


st.markdown(
    "<h3 style='color:#006400;'>rich data</h3>",
    unsafe_allow_html=True
)

st.caption("we have data of 4086 movie, Learn more about movies with rich data, images, and trailers. Browse movies by community-applied tags, . Explore the database with expressive search tools. ,Powered by TMDb API & Machine Learning")
st.image("Screenshot 2025-08-31 031853.png")
st.markdown(
    "<h3 style='color:#006400;'>How do we recommend movies?</h3>",
    unsafe_allow_html=True
)
st.caption("When a user selects a movie, we look at its similarity scores with all other movies.")

st.caption("We then sort the movies by similarity and recommend the top 5 most similar ones.")

st.caption("Example:If you like Inception, the system will recommend movies with similar genres (sci-fi, thriller), directors (Christopher Nolan), or keywords (dreams, heist, subconscious).")

# ✅ Your TMDb API key
API_KEY = "823f953860930d9c73f7545f79ae081c"

# ✅ create a session with retries (to avoid request errors)
session = requests.Session()
retry = Retry(connect=3, backoff_factor=0.5, status_forcelist=[500, 502, 503, 504])
adapter = HTTPAdapter(max_retries=retry)
session.mount("http://", adapter)
session.mount("https://", adapter)

# ✅ function to fetch poster using TMDb API
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
    try:
        response = session.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

        # DEBUGGING: print API response in terminal
        print(f"Movie ID {movie_id} → API Response: {data}")

        if data.get("poster_path"):
            return "https://image.tmdb.org/t/p/w500/" + data["poster_path"]
        else:
            return "https://via.placeholder.com/500x750?text=No+Image"
    except Exception as e:
        print(f"⚠️ Error fetching poster for movie_id {movie_id}: {e}")
        return "https://via.placeholder.com/500x750?text=No+Image"

# ✅ recommendation function
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    # sort movies by similarity score
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id  # ensure this column exists in movies.pkl
        recommended_movies.append(movies.iloc[i[0]].title)
        time.sleep(0.2)  # small pause to avoid API rate limit
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters


# ✅ Load movies and similarity
movies_dict = pickle.load(open("movies.pkl", "rb"))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open("similarity.pkl", "rb"))

# ✅ Streamlit UI
st.title("🎬 Moviebazzar Recommender System")

selected_movie_name = st.selectbox(
    "😎 Pick a Blockbuster",
    movies['title'].values
)

if st.button("🎲 Roll for 5 similar Movie"):
    names, posters = recommend(selected_movie_name)

    cols = st.columns(5)
    for idx, col in enumerate(cols):
        with col:
            st.text(names[idx])
            st.image(posters[idx])
st.title("End.....")