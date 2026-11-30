# Settings for the published site. Used by the deploy workflow and `make build`.

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: F401,F403

SITEURL = "https://msull.github.io"
RELATIVE_URLS = False

FEED_ALL_ATOM = "feeds/all.atom.xml"
CATEGORY_FEED_ATOM = "feeds/{slug}.atom.xml"

# Page-view counts, at https://msull.goatcounter.com. Set only here, so local
# previews are not counted.
GOATCOUNTER = "msull"

# Posts marked `Status: draft` show up in local preview but are never published.
# The plugin does the same for the images and videos they attach.
DRAFT_SAVE_AS = ""
DRAFT_PAGE_SAVE_AS = ""
PLUGIN_PATHS = ["plugins"]
PLUGINS = ["draft_media"]
