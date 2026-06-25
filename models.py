from datetime import datetime, timezone
from enum import Enum
from zoneinfo import ZoneInfo
from werkzeug.security import generate_password_hash, check_password_hash
from slugify import slugify
from markdown import markdown
from extensions import db

from flask_login import UserMixin

NAIROBI = ZoneInfo("Africa/Nairobi")

class PostStatus(Enum):
    DRAFT = "draft"
    PUBLISHED = "published"
    HIDDEN = "hidden"
    TRASHED = "trashed"

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    pw_hash = db.Column(db.String(255), nullable=False)

    def set_password(self, raw): self.pw_hash = generate_password_hash(raw)
    def check_password(self, raw): return check_password_hash(self.pw_hash, raw)

    # @property
    # def get_id(self):
    #     return str(self.id)

    # @property
    # def is_authenticated(self):
    #     return True
    
    # @property
    # def is_anonymous(self):
    #     return False

    # @property
    # def is_active(self):
    #     return True

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(180), nullable=True)
    slug = db.Column(db.String(220), unique=True, nullable=False, index=True)
    body_md = db.Column(db.Text, nullable=False)
    body_html = db.Column(db.Text, nullable=False, default="")
    status = db.Column(db.Enum(PostStatus), default=PostStatus.DRAFT, index=True)
    disable_quirks = db.Column(db.Boolean, default=False)

    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    published_at = db.Column(db.DateTime, nullable=True)
    deleted_at = db.Column(db.DateTime, nullable=True)

    def ensure_slug(self):
        """Create a slug from title or first words of body; ensure uniqueness."""
        base = (self.title or "").strip()
        if not base:
            words = [w for w in self.body_md.replace("#", " ").split() if w.isalpha()]
            base = " ".join(words[:6]) if words else ""
        if not base:
            base = datetime.now(NAIROBI).strftime("untitled-%Y%m%d-%H%M")
        # ascii only, hyphenated
        s = slugify(base, lowercase=True)
        candidate = s
        suffix = 2
        while Post.query.filter_by(slug=candidate).first():
            candidate = f"{s}-{suffix}"
            suffix += 1
        self.slug = candidate

    def render_html(self):
        """Render markdown to HTML. Keep extensions light; add codehilite later if desired."""
        self.body_html = markdown(self.body_md, extensions=["fenced_code", "tables"])

    def publish(self):
        self.status = PostStatus.PUBLISHED
        if not self.published_at:
            self.published_at = datetime.now(timezone.utc)

    def hide(self):
        self.status = PostStatus.HIDDEN

    def trash(self):
        self.status = PostStatus.TRASHED
        self.deleted_at = datetime.now(timezone.utc)

    @staticmethod
    def fmt_date(dt):
        """Return 'Thursday/ 15th August/ 2025' in Nairobi time."""
        if not dt: return ""
        local = dt.astimezone(NAIROBI)
        day = int(local.strftime("%d"))
        suffix = "th" if 11<=day<=13 else {1:"st",2:"nd",3:"rd"}.get(day%10,"th")
        return local.strftime(f"%A/ {day}{suffix} %B/ %Y")

# If you already have Page with extra fields (e.g., title), you can keep it.
# We only use slug ("about"), body_md, body_html, updated_at.

class Page(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(80), unique=True, nullable=False, index=True)  # "about"
    body_md = db.Column(db.Text, nullable=False, default="")
    body_html = db.Column(db.Text, nullable=False, default="")
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc),
                           onupdate=lambda: datetime.now(timezone.utc))

    def render_html(self):
        self.body_html = markdown(self.body_md, extensions=["fenced_code", "tables"])