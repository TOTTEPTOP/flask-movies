from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

movies = [
    {"id": 1, "title": "Железный человек", "year": 2008, "genre": "Фантастика"},
    {"id": 2, "title": "Интерстеллар", "year": 2014, "genre": "Фантастика"},
]
next_id = 3

@app.route("/")
def index():
    query = request.args.get("q", "").strip().lower()
    if query:
        filtered = [m for m in movies if query in m["title"].lower()]
    else:
        filtered = movies
    return render_template("index.html", movies=filtered, query=query)

@app.route("/movies/new")
def new():
    return render_template("new.html")

@app.route("/movies", methods=["POST"])
def create():
    global next_id
    title = request.form.get("title", "").strip()
    year = request.form.get("year", "").strip()
    genre = request.form.get("genre", "").strip()

    if title and year and genre:
        movies.append({
            "id": next_id,
            "title": title,
            "year": int(year),
            "genre": genre,
        })
        next_id += 1

    return redirect(url_for("index"))

@app.route("/movies/<int:movie_id>/edit")
def edit(movie_id):
    movie = next((m for m in movies if m["id"] == movie_id), None)
    if not movie:
        return "Movie not found", 404
    return render_template("edit.html", movie=movie)

@app.route("/movies/<int:movie_id>/edit", methods=["POST"])
def update(movie_id):
    movie = next((m for m in movies if m["id"] == movie_id), None)
    if not movie:
        return "Movie not found", 404

    movie["title"] = request.form.get("title", movie["title"]).strip()
    year = request.form.get("year", "").strip()
    movie["year"] = int(year) if year.isdigit() else movie["year"]
    movie["genre"] = request.form.get("genre", movie["genre"]).strip()

    return redirect(url_for("index"))

@app.route("/movies/<int:movie_id>/delete", methods=["POST"])
def delete(movie_id):
    global movies
    movies = [m for m in movies if m["id"] != movie_id]
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)