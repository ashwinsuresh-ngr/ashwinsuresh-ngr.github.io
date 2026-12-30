# .https://ashwinsuresh-ngr.github.io/

Personal blog built with [Pelican](https://getpelican.com/) and deployed to GitHub Pages via GitHub Actions.

🔗 **Live site:** [https://ashwinsuresh-ngr.github.io/](https://rajacsp.github.io)

## Setup

```bash
pip install -r requirements.txt
```

## Local Development

```bash
make devserver
```

Serves the site locally with auto-reload.

## Build for Production

```bash
make publish
```

Generates the site using `publishconf.py` into the `output/` directory.

## Deployment

Pushes to `main` automatically trigger a GitHub Actions workflow that builds and deploys the site to GitHub Pages.

## Project Structure

```
content/          # Blog posts and pages (Markdown)
content/images/   # Static images
content/pages/    # Static pages (e.g., About)
theme/            # Custom dark Grey & Gold Pelican theme (edit style.less, then run: node_modules/.bin/lessc --compress theme/static/stylesheet/style.less theme/static/stylesheet/style.min.css)
pelicanconf.py    # Development config
publishconf.py    # Production config
```


## Screenshots
![1775872959937](image/README/1775872959937.png)