"""Values that pages can use, for zensical's macros extension.

A page opts in with `render_macros: true` in its front matter.
"""

import re
from pathlib import Path


def define_env(env):
    # The newest changelog entry is the one place a rug version is written.
    changelog = Path(env.project_dir, "docs/rug/changelog.md").read_text()
    env.variables["rug_version"] = "v" + re.search(
        r"^## (\d+\.\d+\.\d+) ", changelog, re.MULTILINE
    ).group(1)
