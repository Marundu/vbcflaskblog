from flask import Blueprint, render_template, request
from sqlalchemy import or_
from extensions import db
from models import Post, PostStatus, Page

bp = Blueprint("public", __name__)

@bp.get("/")
def home():
    posts = (Post.query
             .filter(Post.status==PostStatus.PUBLISHED)
             .order_by(Post.published_at.desc())
             .limit(20).all())
    return render_template("public/home.html", posts=posts)

@bp.get("/about")
def about():
    page = Page.query.filter_by(slug="about").first()
    return render_template("public/about.html", page=page)

@bp.get("/posts")
def posts():
    posts = (Post.query
             .filter(Post.status==PostStatus.PUBLISHED)
             .order_by(Post.published_at.desc()).all())
    return render_template("public/posts.html", posts=posts)

@bp.get("/search")
def search():
    q = request.args.get("q","").strip()
    results = []
    if q:
        like = f"%{q}%"
        results = (Post.query
                   .filter(Post.status==PostStatus.PUBLISHED)
                   .filter(or_(Post.title.ilike(like), Post.body_md.ilike(like)))
                   .order_by(Post.published_at.desc())
                   .all())
    return render_template("public/search.html", q=q, results=results)

@bp.get("/<slug>")
def post_detail(slug):
    post = Post.query.filter_by(slug=slug).first_or_404()
    if post.status != PostStatus.PUBLISHED:
        # Only allow hidden/draft if you are the admin (kept simple: 404)
        return render_template("public/post_detail.html", post=None), 404
    return render_template("public/post_detail.html", post=post)

@bp.app_errorhandler(404)
def not_found(error):
    return render_template("public/404.html"), 404 