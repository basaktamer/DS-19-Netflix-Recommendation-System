import streamlit as st
import pickle
import pandas as pd

# 1. Set Page Configuration
st.set_page_config(page_title="Netflix Recommender", page_icon="🎬")

# 2. Load the Data
def load_data():
    movies = pickle.load(open('movie_list.pkl', 'rb'))
    similarity = pickle.load(open('similarity.pkl', 'rb'))
    return movies, similarity

movies, similarity = load_data()

# 3. Recommendation Logic
def recommend(movie):
    index = movies[movies['Title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    
    recommended_movie_names = []
    for i in distances[1:6]:  # Get top 5
        recommended_movie_names.append(movies.iloc[i[0]].Title)
    return recommended_movie_names

# 4. UI Design
st.title('🎬 Netflix Content-Based Recommender')
st.write("Find movies and TV shows with similar narrative DNA.")

selected_movie = st.selectbox(
    "Type or select a movie/show from the dropdown",
    movies['Title'].values
)

if st.button('Show Recommendation'):
    recommendations = recommend(selected_movie)
    
    st.subheader(f"Because you liked '{selected_movie}', you might also enjoy:")
    for i in recommendations:
        st.write(f"- {i}")

# 5. Add a Footer for your Portfolio
st.markdown("---")
st.caption("Developed as part of the 41-Project Portfolio | Data Science & AWS Agentic Engineering Path")