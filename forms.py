from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, BooleanField, SelectField, SubmitField
from wtforms.validators import DataRequired

class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])

class PostForm(FlaskForm):
    title = StringField("Title")  # optional
    body_md = TextAreaField("Body (Markdown)", validators=[DataRequired()])
    status = SelectField("Status", choices=[("draft","Draft"),("published","Published"),("hidden","Hidden")])
    disable_quirks = BooleanField("Disable quirky effects on this post")
    submit = SubmitField("Save")

class AboutForm(FlaskForm):
    body_md = TextAreaField("About content (Markdown)", validators=[DataRequired()])
    submit = SubmitField("Save")