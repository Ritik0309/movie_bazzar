# 🎬 Moviebazzar - Content Based Movie Recommendation System

> An intelligent movie recommendation system built using Machine Learning that suggests movies similar to the one selected by the user based on movie content such as genres, cast, crew, keywords, and overview.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Content%20Based-green)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![TMDb API](https://img.shields.io/badge/API-TMDb-blueviolet)
![Status](https://img.shields.io/badge/Status-Completed-success)

---

# 📖 Project Overview

Moviebazzar is a **Content-Based Movie Recommendation System** that recommends movies similar to the one selected by the user.

Instead of recommending movies based on user ratings, the system analyzes the **content** of each movie including:

- Genres
- Keywords
- Cast
- Crew
- Movie Overview

Using Natural Language Processing (NLP) techniques and Cosine Similarity, the system identifies movies with similar characteristics and recommends the **Top 5 most relevant movies**.

To enhance the user experience, the application also fetches movie posters dynamically using the **TMDb API**.

---

# 🚀 Demo

### Home Page

- Rich movie recommendation interface
- Movie information
- Dynamic movie posters
- Modern Streamlit UI

---

# 🎯 Objectives

- Build a content-based recommendation engine
- Learn practical Machine Learning concepts
- Understand similarity-based recommendation
- Deploy an interactive Streamlit application

---

# 📂 Project Structure

```
Movie-Recommender-System/
│
├── app.py
├── movies.pkl
├── similarity.pkl
├── tmdb_5000_movies.csv
├── tmdb_5000_credits.csv
├── img.png
├── secondphoto.jpg
├── Screenshot.png
├── requirements.txt
├── README.md
│
└── notebooks/
      Movie Recommendation.ipynb
```

---

# 🛠 Tech Stack

### Programming

- Python

### Libraries

- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Requests
- Pickle

### Machine Learning

- NLP
- CountVectorizer
- Cosine Similarity

### API

- TMDb API

---

# 📊 Dataset

The project uses the **TMDb 5000 Movie Dataset**.

After preprocessing and cleaning,

✅ **4086 movies** are used for recommendation.

Each movie contains information such as:

- Title
- Genres
- Keywords
- Cast
- Crew
- Overview
- Movie ID

---

# ⚙️ Working Principle

The recommendation system follows a **Content-Based Filtering** approach.

```
Movie Selected
        │
        ▼
Extract Movie Features
        │
        ▼
Create Tags
        │
        ▼
Text Vectorization
 (CountVectorizer)
        │
        ▼
Cosine Similarity Matrix
        │
        ▼
Find Top Similar Movies
        │
        ▼
Display Top 5 Recommendations
        │
        ▼
Fetch Posters using TMDb API
```

---

# 🧠 Machine Learning Pipeline

## Step 1

Merge Movies Dataset and Credits Dataset.

↓

## Step 2

Select important features

- Genres
- Keywords
- Cast
- Crew
- Overview

↓

## Step 3

Perform Data Cleaning

- Handle missing values
- Remove duplicates
- Convert JSON strings into lists

↓

## Step 4

Create Tags

Combine

- Genres
- Cast
- Director
- Keywords
- Overview

into a single text feature.

↓

## Step 5

Text Vectorization

Using

```
CountVectorizer
```

↓

## Step 6

Generate Feature Matrix

↓

## Step 7

Calculate

```
Cosine Similarity
```

between every pair of movies.

↓

## Step 8

Save

```
movies.pkl
similarity.pkl
```

↓

## Step 9

Deploy using Streamlit

---

# 🤖 Recommendation Algorithm

When a movie is selected,

1. Find its index in the dataset.

2. Retrieve similarity scores.

3. Sort similarity scores.

4. Ignore the selected movie itself.

5. Recommend the Top 5 similar movies.

6. Fetch posters using TMDb API.

---

# 🖼 Movie Posters

Movie posters are dynamically fetched using

```
TMDb API
```

Example API

```
https://api.themoviedb.org/3/movie/{movie_id}
```

Poster URL

```
https://image.tmdb.org/t/p/w500/
```

If a poster is unavailable,

the application displays a placeholder image.

---

# 📸 Features

✅ Content-Based Recommendation

✅ Top 5 Similar Movies

✅ Dynamic Movie Posters

✅ Fast Recommendation Engine

✅ Streamlit Web Interface

✅ Retry Mechanism for API Calls

✅ Responsive Layout

✅ Interactive UI

---

# 🔄 Recommendation Flow

```
User selects movie
          │
          ▼
Search Movie Index
          │
          ▼
Read Similarity Matrix
          │
          ▼
Sort Similarity Scores
          │
          ▼
Top 5 Similar Movies
          │
          ▼
Fetch Posters from TMDb
          │
          ▼
Display Recommendations
```

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Movie-Recommender-System.git
```

Move into the directory

```bash
cd Movie-Recommender-System
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
streamlit run app.py
```

---

# 📄 Requirements

```
streamlit
pandas
numpy
scikit-learn
requests
pickle
```

---

# 📚 Concepts Used

- Natural Language Processing
- CountVectorizer
- Cosine Similarity
- Feature Engineering
- Machine Learning
- Content-Based Filtering
- API Integration
- Streamlit Deployment
- Pickle Serialization

---

# 🎯 Challenges Faced

- Cleaning TMDb datasets
- Handling missing values
- Creating meaningful text features
- Managing large similarity matrix
- GitHub file size limitation for `similarity.pkl`
- Fetching movie posters reliably
- Handling API failures gracefully using retry mechanisms

---

# 🚀 Future Improvements

- Hybrid Recommendation System
- Collaborative Filtering
- Deep Learning-based Recommendations
- User Authentication
- Movie Search
- Genre-wise Recommendation
- Trending Movies
- IMDb Ratings
- Watchlist Feature
- Deployment on Streamlit Cloud

---

# 📈 Skills Demonstrated

- Python Programming
- Machine Learning
- Data Preprocessing
- NLP
- API Integration
- Streamlit Development
- Git & GitHub
- Data Structures
- Recommendation Systems

---

# 🙏 Acknowledgements

- TMDb (The Movie Database) API
- Scikit-learn
- Streamlit
- Pandas
- NumPy

---

# 👨‍💻 Author

## Ritik

**Electronics & Communication Engineering**

**IIT (ISM) Dhanbad**

### Interested In

- Machine Learning
- Artificial Intelligence
- Data Science
- Software Development
- Recommendation Systems
- Data Analytics

---

⭐ If you found this project useful, don't forget to star the repository!
