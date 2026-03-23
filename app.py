import os
from flask import Flask, render_template, request, redirect, url_for

import requests

app = Flask(__name__)

# ── Unsplash API Configuration ───────────────────────────────────────────────
ACCESS_KEY = os.environ.get("UNSPLASH_ACCESS_KEY", "your_access_key_here")

CATEGORIES = ["Nature", "Technology", "People", "Food", "Travel"]

# ── Helper ────────────────────────────────────────────────────────────────────

def get_photos(category: str, per_page: int = 12) -> list:
    """Fetch photos from the Unsplash API for a given category/query."""
    url = "https://api.unsplash.com/search/photos"
    params = {
        "query": category,
        "per_page": per_page,
        "client_id": ACCESS_KEY,
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code != 200:
            return []
        data = response.json()
        return data.get("results", [])
    except requests.exceptions.RequestException:
        return []


# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    """Landing page – displays category navigation."""
    return render_template("index.html", categories=CATEGORIES)


@app.route("/category/<name>")
def category(name: str):
    """Gallery page for a specific category."""
    photos = get_photos(name)
    return render_template(
        "gallery.html",
        photos=photos,
        category=name,
        categories=CATEGORIES,
    )


@app.route("/search", methods=["GET"])
def search():
    """Optional: custom search feature."""
    query = request.args.get("q", "").strip()
    if not query:
        return redirect(url_for("home"))
    photos = get_photos(query)
    return render_template(
        "gallery.html",
        photos=photos,
        category=query,
        categories=CATEGORIES,
    )


# ── Entry Point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True)
