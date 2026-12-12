# Minimal Jekyll template

A bare-bones multi-page site for GitHub Pages: plain HTML and one tiny CSS file. No JavaScript, no borders, no effects, no web fonts. Four tiny flat placeholder PNGs (about 100 bytes each, one is the logo in the top bar); the page is always white with black text and Arial.

## Structure

| What | File |
|---|---|
| Pages (one file each) | `pages/*.md` |
| Site name / description | `_config.yml` |
| 404 page | `404.md` |
| Layout and menu | `_layouts/default.html`, `_includes/` |
| Styles | `assets/css/style.css` |
| Images | `assets/img/`, inserted with `{% raw %}{% include img.html src="photo.png" w=300 h=200 alt="Description" %}{% endraw %}` |

## Pages

Every file in `pages/` is its own page. The menu is built from the pages that have `nav_order`.

```yaml
---
layout: default
title: About Us          # page heading, menu label and browser title
permalink: /about-us/    # the URL
nav_order: 2             # position in the menu; leave it out to hide the page from the menu
---
```

- **Add a page:** copy a file in `pages/`, change `title`, `permalink` and `nav_order`.
- **Remove a page:** delete its file.
- **Home page:** `pages/home.md` (it has `permalink: /`).
- **Link to a page:** `[About us]({{ '/about-us/' | relative_url }})`

## Deploy

`.github/workflows/pages.yml` builds the site with Jekyll and deploys it to GitHub Pages. Set **Settings → Pages → Build and deployment → Source** to **GitHub Actions**. Pushes to `main` deploy; the **Run workflow** button in the Actions tab works too.

Custom domain: add a `CNAME` file containing the domain.

## Preview locally (optional)

```
docker compose up --build
```

Then open http://localhost:4000

## License

MIT, see `LICENSE`. Started from [jekyll-theme-console](https://github.com/b2a3e8/jekyll-theme-console) (MIT).
