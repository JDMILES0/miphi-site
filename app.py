import os
import glob
import yaml
import frontmatter
import markdown
from datetime import datetime
from flask import Flask, render_template, abort

app = Flask(__name__)

# Optional: switch to "/MiPhi" automatically on GitHub Pages project URLs,
# or "/" when you move to your custom domain (miphi.xyz).
app.config["FREEZER_RELATIVE_URLS"] = True

POSTS_DIR = os.path.join(app.root_path, "content", "posts")
BOOKMARKS_FILE = os.path.join(app.root_path, "data", "bookmarks.yaml")


def load_posts():
    posts = []
    for path in glob.glob(os.path.join(POSTS_DIR, "*.md")):
        post = frontmatter.load(path)
        slug = os.path.splitext(os.path.basename(path))[0]
        raw_date = post.get("date", "2026-01-01")
        if isinstance(raw_date, str):
            date_obj = datetime.strptime(raw_date, "%Y-%m-%d").date()
        else:
            date_obj = raw_date
        posts.append({
            "slug": slug,
            "title": post.get("title", slug),
            "date": date_obj,
            "date_str": date_obj.strftime("%d %b %Y"),
            "tags": post.get("tags", []),
            "summary": post.get("summary", ""),
            "html": markdown.markdown(post.content, extensions=["fenced_code", "tables"]),
        })
    return sorted(posts, key=lambda p: p["date"], reverse=True)


def load_bookmarks():
    if not os.path.exists(BOOKMARKS_FILE):
        return []
    with open(BOOKMARKS_FILE, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    # Supports both top-level list and Sveltia object wrapper (`items: [...]`)
    if isinstance(data, dict):
        return data.get("items", [])
    return data


@app.route("/")
def index():
    posts = load_posts()
    bookmarks = load_bookmarks()
    return render_template("index.html", posts=posts[:3], bookmarks=bookmarks[:4])


@app.route("/blog/")
def blog():
    return render_template("blog.html", posts=load_posts())


@app.route("/blog/<slug>/")
def post(slug):
    for p in load_posts():
        if p["slug"] == slug:
            return render_template("post.html", post=p)
    abort(404)


@app.route("/explainers/")
def explainers():
    bookmarks = load_bookmarks()
    all_tags = sorted({t for b in bookmarks for t in b.get("tags", [])})
    return render_template("explainers.html", bookmarks=bookmarks, all_tags=all_tags)


@app.route("/projects/")
def projects():
    return render_template("projects.html")


if __name__ == "__main__":
    app.run(debug=True)