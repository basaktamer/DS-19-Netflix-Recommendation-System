# 🍿 Netflix Recommendation System (DS-19)

### 🚀 **[Live Demo on Hugging Face Spaces](https://huggingface.co/spaces/aibasak/netflix-recommender-ds19)**

## 📝 Project Overview
This is **Project #19** of my 41-project Data Science portfolio. The goal of this project was to build a content-based recommendation engine that suggests movies and TV shows to users based on their selected title. The system analyzes metadata (cast, description, and genres) of over 8,800 Netflix titles to find the most similar content.

## ⚙️ Technical Stack
* **Language:** Python
* **Libraries:** Pandas, NumPy, Scikit-learn
* **Algorithm:** TF-IDF Vectorization & Cosine Similarity
* **Frontend:** Streamlit
* **Deployment:** Hugging Face Spaces (via Docker SDK)

## 🧠 Model Logic & Workflow
The recommendation engine follows a structured data science pipeline:
1. **Data Preprocessing:** Handled missing values in `cast` and `director` columns.
2. **Feature Engineering:** Combined genres, cast, and descriptions into a single "tags" column.
3. **Text Vectorization:** Converted text data into numerical vectors using **TF-IDF (Term Frequency-Inverse Document Frequency)**.
4. **Similarity Calculation:** Computed the **Cosine Similarity** matrix to measure the "distance" between every title in the dataset.
5. **Deployment:** Serialized the model and movie list using `pickle` for fast retrieval in the web app.

## 📂 Project Structure
* `app.py`: The main Streamlit application logic.
* `movie_list.pkl`: Serialized dataframe containing preprocessed movie titles and IDs.
* `similarity.pkl`: Pre-computed 8000x8000 similarity matrix.
* `requirements.txt`: Environment dependencies for the Hugging Face server.
* `README.md`: Project documentation.

## 🛠️ How to Run Locally
1. Clone the repository to your local machine (e.g., MacBook Pro).
2. Create a virtual environment and install dependencies: 
   ```bash
   pip install -r requirements.txt