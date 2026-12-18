import os
import shutil
from flask_frozen import Freezer
from app import app, load_posts

freezer = Freezer(app)


@freezer.register_generator
def post():
    for p in load_posts():
        yield {"slug": p["slug"]}


if __name__ == "__main__":
    freezer.freeze()
    build_dir = os.path.join(app.root_path, "build")

    # Copy Sveltia CMS admin folder into build/admin
    admin_src = os.path.join(app.root_path, "admin")
    admin_dst = os.path.join(build_dir, "admin")
    if os.path.exists(admin_dst):
        shutil.rmtree(admin_dst)
    shutil.copytree(admin_src, admin_dst)

    # Copy CNAME if you've renamed CNAME.example -> CNAME
    cname_src = os.path.join(app.root_path, "CNAME")
    if os.path.exists(cname_src):
        shutil.copy(cname_src, os.path.join(build_dir, "CNAME"))