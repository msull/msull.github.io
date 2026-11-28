.PHONY: serve build clean

PORT ?= 8001

# Live preview at http://localhost:8001, rebuilding on every save. Includes drafts.
# Use another port with `make serve PORT=8080`.
serve:
	uv run pelican --autoreload --listen --port $(PORT)

# Build exactly what gets published (no drafts) into blog-output/.
build:
	uv run pelican -s publishconf.py

clean:
	rm -rf blog-output
