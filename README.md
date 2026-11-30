# msull.github.io

A small [Pelican](https://getpelican.com) blog: Markdown files in, static site out.
Pushing to `main` publishes it.

## Write

```console
$ ./new.py article "DynamoDB with Automatic Blob Fields in S3"
$ ./new.py snippet "Python Enum Reference"
$ ./new.py link "Streamlit Sortables" https://github.com/ohtaman/streamlit-sortables
```

Each command creates a dated Markdown file and prints its path. The folder decides
what kind of post it is:

| Folder              | Kind    | Use it for                                      |
|---------------------|---------|-------------------------------------------------|
| `content/blog/`     | article | Longer writing                                  |
| `content/snippets/` | snippet | Code and quick references                       |
| `content/links/`    | link    | Something found elsewhere, with a note about it |
| `content/pages/`    | page    | About, Tools: pages outside the timeline        |

A post starts with a few `Key: value` lines, then a blank line, then Markdown:

```markdown
Title: Streamlit Sortables
Date: 2024-11-14 15:05
Tags: streamlit, python
Link: https://github.com/ohtaman/streamlit-sortables

Sort and hide items in a list with a nice UI.
```

`Title` and `Date` are required. The optional lines:

- `Tags:` comma-separated.
- `Link:` the URL a link post points at.
- `Summary:` one line shown under the title in post lists.
- `Status: draft` keeps the post out of the published site. It still shows in
  local preview, under `/drafts/`.
- `Author:` shown as a byline when it is not you.

## Code blocks

Fenced blocks are highlighted, labelled with their language, and get a copy button.

````markdown
```python title="app/models.py" hl_lines="2 3" linenums="1"
def greet(name: str) -> str:
    message = f"Hello, {name}!"
    return message
```
````

`title` replaces the language label, `hl_lines` highlights lines, and `linenums`
numbers them from the given start. All three are optional.

## Images and files

Put an image next to the post and reference it with `{attach}`:

```markdown
![Paste button]({attach}paste-button-example.png)
```

For a caption, use a `<figure>`. The same works around a `<video>`:

```html
<figure>
  <img src="{attach}bear.jpg" alt="What the picture shows" width="1320" height="910">
  <figcaption>The caption, set smaller and greyer than the text.</figcaption>
</figure>
```

For a diagram or chart drawn in dark ink on a clear background, add `class="ink"`
to the `<img>`. It then turns to light ink in dark mode. Draw the file for light
mode only, with no dark-mode rule of its own.

Files attached to a draft stay out of the published site along with the draft.

Link to another post with `[text]({filename}other-post.md)`.

Any standalone `.html` file dropped into `content/extra/` is published untouched at
`/extra/<name>.html`. That is where the tools linked from the Tools page live.

## Preview and publish

```console
$ make serve    # http://localhost:8001, rebuilds on save, includes drafts
$ make build    # exactly what gets published, into blog-output/
```

Both need [uv](https://docs.astral.sh/uv/), which installs everything else on first run.

To publish, push to `main`. The workflow in `.github/workflows/pelican.yml` builds
the site and pushes it to the `gh-pages` branch.

## Change how it looks

- `themes/plain/static/style.css`: colours and fonts are variables at the top of the file.
- `themes/plain/templates/`: the HTML, one small file per page type.
- `pelicanconf.py`: site name, tagline, header menu, footer links.
- `publishconf.py`: settings for the published site only, such as the
  [GoatCounter](https://www.goatcounter.com) page-view counter.

## Markdown notes

- Nested list items need four spaces of indent.
- Bare URLs become links, `~~text~~` strikes through, and `- [ ]` makes a checkbox.
- Tables and footnotes (`[^1]`) work as on GitHub.
