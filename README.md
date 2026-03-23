# 📷 Photo Gallery – Flask Mini Project

A server-rendered web application built with **Flask** that fetches and displays images from the **Unsplash API** in a categorised gallery interface.

---

## 👥 Group Members

<!-- Replace with your actual group members -->
- Member 1 – Name
- Member 2 – Name
- Member 3 – Name

---

## 🚀 Features Implemented

| Feature | Description |
|---|---|
| **Category Navigation** | Persistent top navbar with links for Nature, Technology, People, Food and Travel |
| **Image Gallery** | Responsive CSS Grid displaying 12 images per category |
| **Dynamic Routes** | `/category/<name>` serves a gallery for any category name |
| **Search** | `/search?q=<query>` lets users search for any custom topic |
| **Error Handling** | Graceful "no results" page when the API returns no images |
| **Photographer Credit** | Hover overlay shows the photographer's name on each photo |
| **Responsive Design** | Layout adapts cleanly to mobile, tablet, and desktop screens |

---

## 🛠️ Tech Stack

- **Python 3** / **Flask** – web framework & routing
- **Jinja2** – server-side HTML templating
- **requests** – HTTP client for Unsplash API calls
- **CSS3** (CSS Variables, Flexbox, Grid) – styling & layout

---

## 📁 Project Structure

```
flaskminiproject/
│
├── app.py                  # Flask application: routes & API helper
├── README.md
│
├── templates/
│   ├── base.html           # Shared layout (navbar, footer)
│   ├── index.html          # Home page – category cards
│   └── gallery.html        # Gallery page – image grid + tabs
│
└── static/
    └── styles.css          # All application styles
```

---

## ⚙️ Setup & Running Locally

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd flaskminiproject
```

### 2. Create and activate a virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install flask requests
```

### 4. Add your Unsplash API key

Open `app.py` and replace the placeholder, **or** set an environment variable:

```bash
# Option A – environment variable (recommended)
export UNSPLASH_ACCESS_KEY="your_access_key_here"   # macOS / Linux
set UNSPLASH_ACCESS_KEY=your_access_key_here        # Windows

# Option B – edit app.py directly
ACCESS_KEY = "your_access_key_here"
```

> Get a free key at <https://unsplash.com/developers>

### 5. Run the application

```bash
python app.py
```

Open your browser at **http://127.0.0.1:5000**

---

## 🌐 Routes

| Route | Description |
|---|---|
| `/` | Home page with category cards |
| `/category/<name>` | Gallery for the given category |
| `/search?q=<query>` | Gallery for a custom search query |

---

## 💡 Data Flow

```
Browser Request
    │
    ▼
Flask Route (app.py)
    │  calls get_photos(category)
    ▼
Unsplash API  ──►  JSON response (list of photo objects)
    │
    ▼
render_template(gallery.html, photos=photos)
    │  Jinja2 loops over photos, injects URLs & metadata
    ▼
HTML Response sent to Browser
```

---

## 🧩 Challenges & Solutions

| Challenge | Solution |
|---|---|
| Keeping the active nav-link highlighted across pages | Used `request.path` in `base.html` to compare the current URL against each category link |
| API errors / network timeouts | Wrapped `requests.get()` in a `try/except` block; returns an empty list on failure so the template shows the "no results" message instead of crashing |
| Mobile layout for the navbar | Used `flex-wrap: wrap` so the nav links, brand, and search form stack neatly on small screens |

---

## 📝 License

This project was created for educational purposes as part of a Flask mini-project assignment.
