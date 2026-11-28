AUTHOR = "Sully"
SITENAME = "Sully's Page"
SITESUBTITLE = "Articles, code snippets and links."
SITEURL = ""

TIMEZONE = "America/Los_Angeles"
DEFAULT_LANG = "en"
DEFAULT_DATE_FORMAT = "%B %-d, %Y"

# --- Content -----------------------------------------------------------------
# A post's kind comes from the folder it lives in:
#   content/blog/      -> articles
#   content/snippets/  -> code snippets and references
#   content/links/     -> link posts (add a `Link: https://...` line)
PATH = "content"
ARTICLE_PATHS = ["blog", "snippets", "links"]
PAGE_PATHS = ["pages"]

# Copied to the site as-is. Any standalone .html dropped in content/extra/ is
# published at /extra/<name>.html.
STATIC_PATHS = ["images", "extra"]
IGNORE_FILES = ["**/.*", "snippet.html"]  # snippet.html is a scratch file

# Label shown next to each post, keyed by folder name.
KIND_LABELS = {"blog": "article", "snippets": "snippet", "links": "link"}

# Header navigation: (label, path relative to the site root).
MENU = [
    ("Articles", "category/blog.html"),
    ("Snippets", "category/snippets.html"),
    ("Links", "category/links.html"),
    ("Tools", "pages/tools-and-toys.html"),
    ("About", "pages/about.html"),
]

# Footer links.
SOCIAL = [
    ("GitHub", "https://github.com/msull/"),
    ("LinkedIn", "https://www.linkedin.com/in/msullenberger/"),
]

# --- Markdown ----------------------------------------------------------------
MARKDOWN = {
    "extension_configs": {
        # Tables, footnotes, attribute lists, and fenced code blocks that
        # accept title="...", hl_lines="..." and linenums="1".
        "pymdownx.extra": {},
        "pymdownx.highlight": {
            "auto_title": True,  # label each block with its language
            "auto_title_map": {"Text Only": "Text", "Bash Session": "Console"},
            "linenums_style": "pymdownx-inline",
        },
        "pymdownx.magiclink": {},  # bare URLs become links
        "pymdownx.tilde": {},  # ~~strikethrough~~
        "pymdownx.tasklist": {},  # - [ ] checkboxes
        "markdown.extensions.toc": {"permalink": "#"},  # heading anchors
        "markdown.extensions.meta": {},
    },
    "output_format": "html5",
}

# --- Output ------------------------------------------------------------------
THEME = "themes/plain"
OUTPUT_PATH = "blog-output"
DELETE_OUTPUT_DIRECTORY = True
RELATIVE_URLS = True
DEFAULT_PAGINATION = 30

DIRECT_TEMPLATES = ["index", "tags", "archives", "404"]
AUTHOR_SAVE_AS = ""

# Feeds are only generated for the published site (see publishconf.py).
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
