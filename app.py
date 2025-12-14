import pickle
import streamlit as st

# ---------- Page Config ----------
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="centered"
)

# ---------- Recommendation Logic ----------
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movie_names = []

    for i in distances[1:6]:
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names


# ---------- Custom CSS ----------
st.markdown("""
<style>
.header {
    text-align: center;
    padding: 20px;
    border-radius: 12px;
    background: linear-gradient(135deg, #1f2937, #111827);
    color: white;
}

.subtitle {
    color: #d1d5db;
    margin-top: -10px;
}

.movie-card {
    padding: 14px;
    margin-bottom: 12px;
    border-radius: 12px;
    background-color: #ffffff;
    border: 1px solid #e5e7eb;
    font-size: 16px;
    color: #1f2937;
    box-shadow: 0 4px 10px rgba(0,0,0,0.04);
}
</style>
""", unsafe_allow_html=True)


# ---------- UI ----------
st.markdown("""
<div class="header">
    <h1>🎬 Movie Recommender System</h1>
    <p class="subtitle">Find movies similar to your favorite one</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ---------- Load Data ----------
movies = pickle.load(open('movie_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# ---------- Movie Selector ----------
selected_movie = st.selectbox(
    "🎥 Select a movie",
    movies['title'].values
)

# ---------- Button ----------
if st.button("✨ Show Recommendations", use_container_width=True):
    recommendations = recommend(selected_movie)

    st.divider()
    st.subheader("📌 Recommended Movies")

    for i, movie in enumerate(recommendations, start=1):
        st.markdown(
            f"""
            <div class="movie-card">
                <strong style="color:#f59e0b;">{i}.</strong> 🎬 {movie}
            </div>
            """,
            unsafe_allow_html=True
        )
