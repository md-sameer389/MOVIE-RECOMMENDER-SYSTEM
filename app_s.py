import streamlit as st
import pickle
import pandas as pd
import requests

# ====================
# TMDB API Key
# ====================



API_KEY = "be1567862973896107091a318c6a6605"  # 🔑 Replace this with your TMDB API key


# ====================
# Fetch movie details from TMDB
# ====================
def fetch_movie_details(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        poster_path = data.get('poster_path', '')
        poster_url = f"https://image.tmdb.org/t/p/w500{poster_path}" if poster_path else ""

        title = data.get('title', 'Unknown')
        rating = data.get('vote_average', 'N/A')
        overview = data.get('overview', 'No overview available.')

        return title, poster_url, rating, overview
    except Exception as e:
        return "Unknown", "", "N/A", f"Failed to fetch movie details: {e}"


# ====================
# Recommendation Logic
# ====================
def recommend(movie):
    try:
        movie_index = movies[movies['title'] == movie].index[0]
        distances = similarity[movie_index]
        movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

        recommended = []
        for i in movies_list:
            movie_id = movies.iloc[i[0]].movie_id
            details = fetch_movie_details(movie_id)
            recommended.append(details)
        return recommended
    except Exception as e:
        st.error(f"Failed to generate recommendations: {e}")
        return []


# ====================
# Load Data
# ====================
try:
    movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
    similarity = pickle.load(open('similarity.pkl', 'rb'))
    movies = pd.DataFrame(movies_dict)
except FileNotFoundError as e:
    st.error("❌ Required data files not found. Make sure 'movies_dict.pkl' and 'similarity.pkl' exist.")
    st.stop()

# ====================
# Streamlit UI
# ====================
st.set_page_config(page_title="Movie Recommender", layout="wide")
st.title("🎬 Movie Recommender System")

selected_movie_name = st.selectbox(
    "Search for a movie:",
    movies['title'].values
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie_name)

    # Display recommendations in grid (3 per row)
    for i in range(0, len(recommendations), 3):
        cols = st.columns(3)
        for j, col in enumerate(cols):
            if i + j < len(recommendations):
                title, poster, rating, overview = recommendations[i + j]
                with col:
                    if poster:
                        try:
                            st.image(poster, use_container_width=True)
                        except Exception as e:
                            st.error(f"Image failed to load: {e}")
                    else:
                        st.warning("No poster available.")

                    st.markdown(f"### {title}")
                    st.markdown(f"⭐ **Rating:** {rating}/10")
                    st.caption(overview[:200] + "..." if overview else "No overview available.")

