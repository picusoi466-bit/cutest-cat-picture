# Cutest Cat Picture Showdown (u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
# Copies the pre-rendered entry.png to /output/entry.png (MAKEFUN_OUTPUT_DIR when set).
# Standard library only: the grader has no Pillow installed.
# Gate: whole PNG or JPEG, at most 1 MiB and 1024 by 1024 pixels.
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
shutil.copyfile(SRC, os.path.join(out, "entry.png"))
