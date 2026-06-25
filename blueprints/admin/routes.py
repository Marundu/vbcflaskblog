from flask import Blueprint, render_template, redirect, url_for, flash, session, request, make_response
from flask_login import login_user, logout_user, login_required, current_user
from extensions import db
from models import User, Post, PostStatus, Page
from forms import LoginForm, PostForm, AboutForm
from utils import admin_required

bp = Blueprint("admin", __name__, url_prefix="/admin")

@bp.route("/login", methods=["GET","POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        u = User.query.filter_by(username=form.username.data).first()
        if u and u.check_password(form.password.data):
            login_user(u, remember=True)
            # Redirect to next page if specified, otherwise dashboard
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for("admin.dashboard"))
        flash("Invalid credentials", "error")
    return render_template("admin/login.html", form=form)

@bp.route("/logout", methods=["GET", "POST"])
@login_required
def logout():
    logout_user()
    # Clear the entire session for security
    session.clear()
    flash("You have been logged out successfully", "success")
    
    # Create response and clear remember cookie
    response = make_response(redirect(url_for("public.home")))
    response.set_cookie('remember_token', '', expires=0)
    return response

@bp.get("/")
@login_required
@admin_required
def dashboard():
    posts = Post.query.order_by(Post.updated_at.desc()).all()
    return render_template("admin/dashboard.html", posts=posts)

@bp.route("/about", methods=["GET", "POST"])
@login_required
@admin_required
def edit_about():
    # Get or create the single About page
    page = Page.query.filter_by(slug="about").first()
    if not page:
        page = Page(slug="about", body_md="Write your About page in Markdown…")
        page.render_html()
        db.session.add(page)
        db.session.commit()

    form = AboutForm(obj=page)
    if form.validate_on_submit():
        page.body_md = form.body_md.data
        page.render_html()
        db.session.commit()
        flash("About page saved", "success")
        return redirect(url_for("public.about"))

    return render_template("admin/about_form.html", form=form)

@bp.route("/post/new", methods=["GET","POST"])
@login_required
@admin_required
def post_new():
    form = PostForm()
    if form.validate_on_submit():
        p = Post(title=form.title.data or None,
                 body_md=form.body_md.data,
                 status=PostStatus(form.status.data),
                 disable_quirks=form.disable_quirks.data)
        p.ensure_slug()
        p.render_html()
        if p.status == PostStatus.PUBLISHED:
            p.publish()
        db.session.add(p)
        db.session.commit()
        flash("Post saved", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("admin/post_form.html", form=form, mode="new")

@bp.route("/post/<int:pid>/edit", methods=["GET","POST"])
@login_required
def post_edit(pid):
    p = Post.query.get_or_404(pid)
    form = PostForm(obj=p)
    if form.validate_on_submit():
        p.title = form.title.data or None
        p.body_md = form.body_md.data
        p.status = PostStatus(form.status.data)
        p.disable_quirks = form.disable_quirks.data
        p.render_html()
        if p.status == PostStatus.PUBLISHED:
            p.publish()
        db.session.commit()
        flash("Post updated", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("admin/post_form.html", form=form, mode="edit", post=p)

@bp.post("/post/<int:pid>/hide")
@login_required
def post_hide(pid):
    p = Post.query.get_or_404(pid)
    p.hide()
    db.session.commit()
    flash("Post hidden", "success")
    return redirect(url_for("admin.dashboard"))

@bp.post("/post/<int:pid>/publish")
@login_required
def post_publish(pid):
    p = Post.query.get_or_404(pid)
    p.publish()
    db.session.commit()
    flash("Post published", "success")
    return redirect(url_for("admin.dashboard"))

@bp.post("/post/<int:pid>/trash")
@login_required
def post_trash(pid):
    p = Post.query.get_or_404(pid)
    p.trash()
    db.session.commit()
    flash("Post moved to trash", "success")
    return redirect(url_for("admin.dashboard"))

@bp.get("/trash")
@login_required
def trash():
    items = Post.query.filter_by(status=PostStatus.TRASHED).all()
    return render_template("admin/trash.html", posts=items)

@bp.post("/post/<int:pid>/restore")
@login_required
def post_restore(pid):
    p = Post.query.get_or_404(pid)
    p.status = PostStatus.DRAFT
    p.deleted_at = None
    db.session.commit()
    flash("Post restored", "success")
    return redirect(url_for("admin.trash"))

@bp.post("/post/<int:pid>/delete")
@login_required
def post_delete(pid):
    p = Post.query.get_or_404(pid)
    db.session.delete(p)
    db.session.commit()
    flash("Post permanently deleted", "warning")
    return redirect(url_for("admin.trash"))

@bp.route("/debug-auth")
def debug_auth():
    from flask_login import current_user
    return {
        "authenticated": current_user.is_authenticated,
        "user_id": getattr(current_user, 'id', None),
        "username": getattr(current_user, 'username', None),
        "is_anonymous": current_user.is_anonymous
    }

@bp.route("/debug-template")
def debug_template():
    return render_template("admin/debug.html")