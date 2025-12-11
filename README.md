# Movie Recommender System

A content-based movie recommendation engine that suggests movies similar to a user's input movie using machine learning and natural language processing techniques.

## 📋 Overview

This project builds a recommendation system that analyzes movie features (genres, keywords, cast, crew, and plot synopsis) to find and recommend the most similar movies. It uses **cosine similarity** to measure how alike two movies are based on their combined textual attributes.

## ✨ Features

- **Content-Based Filtering**: Recommends movies based on genre, keywords, cast, director, and overview
- **Text Preprocessing**: Applies stemming and stop-word removal for better feature extraction
- **Vectorization**: Converts text features into numerical vectors using CountVectorizer
- **Similarity Computation**: Uses cosine similarity to measure movie relationships
- **Top-N Recommendations**: Returns the top 5 most similar movies for any given movie
- **Persistent Storage**: Saves processed data and similarity matrices using pickle

## 🛠️ How It Works

### 1. **Data Loading & Merging**
- Loads two TMDB datasets: `tmdb_5000_movies.csv` and `tmdb_5000_credits.csv`
- Merges datasets on movie titles to combine movie info with cast/crew details

### 2. **Feature Engineering**
Extracts and processes:
- **Genres**: Movie categories
- **Keywords**: Tags associated with the movie
- **Cast**: Top 3 actors in the movie
- **Crew**: Director information
- **Overview**: Plot synopsis text

All features are combined into a single "tags" column with spaces removed from multi-word entries.

### 3. **Text Processing**
- Converts all text to lowercase
- Applies **Porter Stemmer** to reduce words to their root forms
- Removes English stop words

### 4. **Vectorization**
- Uses **CountVectorizer** (5000 features) to convert text into numerical vectors
- Each movie is represented as a vector of word frequencies

### 5. **Similarity Computation**
- Calculates **cosine similarity** between all movie vectors
- Creates a similarity matrix for quick lookups

### 6. **Recommendation Generation**
- For any input movie, retrieves its similarity scores with all other movies
- Returns the top 5 most similar movies (excluding itself)

## 📊 Dataset

**TMDB 5000 Movies Dataset**
- **tmdb_5000_movies.csv**: 5000 movies with metadata (title, genres, keywords, overview, etc.)
- **tmdb_5000_credits.csv**: Cast and crew information for each movie

After cleaning (removing missing values and duplicates), the final dataset contains movies with complete information.

## 🚀 Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Required Libraries
```bash
pip install pandas numpy scikit-learn nltk
```

### Download NLTK Data (for Porter Stemmer)
```python
import nltk
nltk.download('punkt')  # Optional, for tokenization
```

## 📖 Usage

### Basic Usage

```python
# Run the recommender notebook
jupyter notebook recommender.ipynb
```

### Get Movie Recommendations

```python
# Recommend movies similar to "John Carter"
recommend('John Carter')
```

**Output:**
```
➡ Avatar
➡ Star Wars: Episode IV - A New Hope
➡ Prometheus
➡ Aliens
➡ Interstellar
```

### Custom Recommendations

```python
# Get recommendations for any movie in the dataset
recommend('The Avengers')
recommend('Inception')
recommend('Titanic')
```

## 📁 Project Structure

```
MOVIE RECOMMENDER/
├── README.md                      # Project documentation
├── recommender.ipynb              # Main notebook with full implementation
├── code.ipynb                     # Cleaner version of the implementation
├── tmdb_5000_movies.csv          # Movies dataset
├── tmdb_5000_credits.csv         # Credits dataset
├── movies.pkl                    # Serialized movie dataframe (generated)
├── similarity.pkl                # Serialized similarity matrix (generated)
└── movies_dict.pkl               # Serialized movie dictionary (generated)
```

## 🔧 Code Structure

### Key Functions

**`convert(obj)`**: Extracts names from JSON-like string (genres, keywords)

**`convert_cast(obj)`**: Extracts top 3 actors from cast data

**`fetch_director(obj)`**: Extracts director name from crew data

**`stem(text)`**: Applies Porter Stemmer to tokenized text

**`recommend(movie)`**: Main function to get top 5 recommendations
- Input: Movie title (string)
- Output: Prints top 5 similar movies

## 💡 Key Technologies

| Technology | Purpose |
|-----------|---------|
| **Pandas** | Data manipulation and loading |
| **NumPy** | Numerical operations |
| **Scikit-learn** | CountVectorizer, cosine similarity |
| **NLTK** | Porter Stemmer for text processing |
| **Python** | Core programming language |

## 📈 Performance

- **Dataset Size**: ~5000 movies
- **Feature Vector Size**: 5000 dimensions
- **Similarity Matrix Size**: ~25M values
- **Recommendation Time**: < 1ms per query

## 🎯 How Recommendations Work - Example

For "John Carter":
1. Movie is found in dataset → index = X
2. Similarity vector for movie X is retrieved
3. Top 5 highest similarity scores are identified
4. Corresponding movie titles are returned

**Why these movies?**
- Similar genres (Sci-Fi, Action, Adventure)
- Common keywords (Space, Aliens, Futuristic)
- Similar plot themes
- Comparable production quality and cast

## 🔮 Future Enhancements

- **Collaborative Filtering**: Combine with user ratings for better recommendations
- **Hybrid Model**: Merge content-based and collaborative approaches
- **Web Interface**: Build a Flask/Django web app for easy access
- **User Ratings**: Incorporate user feedback to improve recommendations
- **Advanced NLP**: Use Word2Vec or BERT embeddings instead of CountVectorizer
- **API Endpoint**: Create REST API for integration with other applications
- **Top-K Metrics**: Add evaluation metrics (precision, recall, NDCG)

## ⚠️ Limitations

- **Cold Start Problem**: Cannot recommend new movies without training data
- **Content Only**: Ignores user preferences and viewing history
- **Scalability**: Computing full similarity matrix becomes slow with millions of movies
- **Data Quality**: Relies on complete and accurate movie metadata

## 📝 Notes

- Movie titles are case-sensitive; use exact titles from the dataset
- If a movie isn't found, the system will display an error message
- The pickled files allow quick loading for future use without reprocessing

## 📧 Author

Created as a portfolio project demonstrating skills in:
- Data preprocessing and feature engineering
- Natural language processing
- Machine learning with scikit-learn
- Python data science workflow

---

**Last Updated**: December 2025

