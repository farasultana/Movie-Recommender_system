# import streamlit as st
# import pickle
# import pandas as pd
# import requests
#
# def fetch_poster(movie_id):
#     url = f"https://api.themoviedb.org/3/movie/{movie_id}"
#
#     try:
#         response = requests.get(
#             url,
#             params={
#                 "api_key": "YOUR_API_KEY",
#                 "language": "en-US"
#             },
#             timeout=10
#         )
#
#         response.raise_for_status()
#         data = response.json()
#
#         if data.get('poster_path'):
#             return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
#
#         return None
#
#     except requests.exceptions.RequestException:
#         return None
#
#
#
#
# def recommend(movie):
#
#     movie_index = movies[movies['title'] == movie].index[0]
#
#     distances = similarity[movie_index]
#
#     movies_list = sorted(
#         list(enumerate(distances)),
#         reverse=True,
#         key=lambda x: x[1]
#     )[1:6]
#
#     recommended_movies = []
#
#     for i in movies_list:
#         recommended_movies.append(movies.iloc[i[0]].title)
#
#     return recommended_movies
#
#
# # def recommend(movie):
# #     movie_index = movies[movies['title'] == movie].index[0]
# #     distances = similarity[movie_index]
# #     movies_list = sorted(
# #         list(enumerate(similarity[0])), reverse=True,key=lambda x: x[1])[1:6]
# #     recommended_movies = []
# #     recommended_movies_posters = []
# #     for i in movies_list:
# #         movie_id = movies.iloc[i[0]].movie_id
# #         recommended_movies.append(movies.iloc[i[0]].title)
# #         recommended_movies_posters.append(fetch_poster(movie_id))
# #     return recommended_movies,recommended_movies_posters
#
#
# movies_dict = pickle.load(open("movie_dict.pkl", "rb"))
# movies = pd.DataFrame(movies_dict)
# similarity = pickle.load(open("similarity.pkl", "rb"))
#
# st.title('Movie Recommender System')
#
# selected_movie_name = st.selectbox(
#     'How would you like to contacted?',
#     movies['title'].values)
#
#
# if st.button('Recommend'):
#
#     names = recommend(selected_movie_name)
#
#     cols = st.columns(5)
#
#     for i in range(len(names)):
#         with cols[i]:
#             st.write(names[i])
#
# # if st.button('Recommend'):
# #
# #     names, posters = recommend(selected_movie_name)
# #
# #     cols = st.columns(5)
# #
# #     for i in range(len(names)):
# #         with cols[i]:
# #             st.write(names[i])
# #
# #             if posters[i]:
# #                 st.image(posters[i])
# #             else:
# #                 st.warning("Poster unavailable")


# new code

import streamlit as st
import pickle
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #202b40);
    color: white;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #ff4b6e;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 17px;
    margin-bottom: 30px;
}

.movie-card {
    background: #29364d;
    padding: 22px;
    border-radius: 14px;
    text-align: center;
    border: 1px solid #465570;
    margin-bottom: 12px;
}

.movie-number {
    color: #ff7892;
    font-size: 14px;
    font-weight: bold;
}

.movie-name {
    color: white;
    font-size: 17px;
    font-weight: bold;
    margin-top: 10px;
}

.stButton > button {
    background: #ff4b6e;
    color: white;
    border-radius: 10px;
    border: none;
    height: 45px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background: #e83258;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# Load movie data
@st.cache_data
def load_data():
    movies_dict = pickle.load(open("movie_dict.pkl", "rb"))
    movies = pd.DataFrame(movies_dict)
    similarity = pickle.load(open("similarity.pkl", "rb"))
    return movies, similarity


movies, similarity = load_data()


# Recommendation function
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movies = []

    for index, score in movies_list:

        if index == movie_index:
            continue

        recommended_movies.append(
            movies.iloc[index]['title']
        )

        if len(recommended_movies) == 5:
            break

    return recommended_movies


# Header
st.markdown(
    '<div class="main-title">🎬 Movie Recommender System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Discover movies you will love. '
    'Select a movie and explore similar recommendations!</div>',
    unsafe_allow_html=True
)

st.divider()


# Movie selection
st.subheader("🍿 Find Your Next Movie")

selected_movie = st.selectbox(
    "Search or select your favourite movie",
    movies['title'].values
)


# Buttons
col1, col2 = st.columns(2)

with col1:
    recommend_button = st.button("✨ Recommend Movies")

with col2:
    clear_button = st.button("🔄 Clear Results")


# Session state
if "recommendations" not in st.session_state:
    st.session_state.recommendations = []

if clear_button:
    st.session_state.recommendations = []
    st.rerun()

if recommend_button:
    st.session_state.recommendations = recommend(selected_movie)


# Display recommendations
if st.session_state.recommendations:

    st.divider()

    st.subheader("🌟 Recommended Movies")

    st.success(
        f"Because you selected: {selected_movie}"
    )

    recommendations = st.session_state.recommendations

    for i in range(0, len(recommendations), 2):

        cols = st.columns(2)

        for j in range(2):

            index = i + j

            if index < len(recommendations):

                with cols[j]:

                    st.markdown(f"""
                    <div class="movie-card">
                        <div class="movie-number">
                            RECOMMENDATION #{index + 1}
                        </div>
                        <div class="movie-name">
                            🎥 {recommendations[index]}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

    st.balloons()

else:
    st.info(
        "👆 Select a movie and click Recommend Movies "
        "to discover five similar movies."
    )


st.divider()

st.markdown(
    "<center>🎬 Made with Python and Streamlit</center>",
    unsafe_allow_html=True
)

