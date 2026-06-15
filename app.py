from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load CSV
movies_df = pd.read_csv("movies.csv")

def recommend(query, top_n=6):
    query = query.lower()
    
    # Match by movie title
    title_match = movies_df[movies_df['Movie'].str.lower() == query]
    if not title_match.empty:
        genre = title_match['Genre'].values[0].split("|")[0]
        recs = movies_df[movies_df['Genre'].str.contains(genre, case=False)]
        recs = recs.sort_values(by="Rating", ascending=False).head(top_n)
        return recs
    
    # Match by genre
    genre_match = movies_df[movies_df['Genre'].str.lower().str.contains(query)]
    if not genre_match.empty:
        recs = genre_match.sort_values(by="Rating", ascending=False).head(top_n)
        return recs
    
    # Default: top rated movies
    return movies_df.sort_values(by="Rating", ascending=False).head(top_n)

@app.route("/", methods=["GET", "POST"])
def index():
    movie = None
    result = []
    if request.method == "POST":
        movie = request.form["movie"]
        result = recommend(movie).to_dict(orient="records")
    return render_template("index.html", movie=movie, result=result)

if __name__ == "__main__":
    app.run(debug=True)
