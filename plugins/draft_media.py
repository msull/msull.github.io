"""Keep files attached to drafts out of the published site.

Pelican copies every file a post or page references with {attach} or {static},
drafts included. publishconf.py skips the draft pages themselves, so without
this their images and videos would still be published. A file that something
published also uses is kept.
"""

from pelican import signals

PUBLISHED = ["articles", "hidden_articles", "pages", "hidden_pages"]
DRAFTS = ["drafts", "draft_pages"]


def links(context, keys):
    found = set()
    for key in keys:
        for item in context.get(key, []):
            found |= item.get_static_links()
    return found


# Runs once articles and pages are both read, before static files are collected.
def drop_draft_media(generator):
    context = generator.context
    context["static_links"] -= links(context, DRAFTS) - links(context, PUBLISHED)


def register():
    signals.page_generator_finalized.connect(drop_draft_media)
