# For Admin creation and for backup 

import os, shutil
from datetime import datetime
from flask import current_app
from flask.cli import with_appcontext
import click
from models import User
from extensions import db

from seeds.avocados import (
    seed_avocados_command,
    seed_avocados_clear_command,
)


@click.command("create-admin")
@with_appcontext
def create_admin():
    username = click.prompt("Admin username", default="admin")
    pw = click.prompt("Password", hide_input=True, confirmation_prompt=True)
    if User.query.filter_by(username=username).first():
        click.echo("User exists.")
        return
    u = User(username=username); u.set_password(pw)
    db.session.add(u); db.session.commit()
    click.echo("Admin created.")

@click.command("backup")
@with_appcontext
def backup():
    uri = current_app.config["SQLALCHEMY_DATABASE_URI"]
    if not uri.startswith("sqlite:///"):
        click.echo("Backup helper is only for SQLite.")
        return
    db_path = uri.replace("sqlite:///","")
    if not os.path.exists(db_path):
        click.echo("No DB file found.")
        return
    os.makedirs("backups", exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = f"backups/blog-{ts}.sqlite3"
    shutil.copy2(db_path, dest)
    click.echo(f"Backup written to {dest}")


def register(app):
    app.cli.add_command(create_admin)
    app.cli.add_command(backup)
    
    # Avocado demo content (lives in seeds/)
    app.cli.add_command(seed_avocados_command)
    app.cli.add_command(seed_avocados_clear_command)