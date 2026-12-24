"""Values that pages can use, for zensical's macros extension.

A page opts in with `render_macros: true` in its front matter.
"""

import re
from pathlib import Path


def define_env(env):
    # The newest changelog entry is the one place a project's version is written.
    for project in ("rug", "wut"):
        changelog = Path(env.project_dir, f"docs/{project}/changelog.md").read_text()
        env.variables[f"{project}_version"] = "v" + re.search(
            r"^## (\d+\.\d+\.\d+) ", changelog, re.MULTILINE
        ).group(1)
