# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

„დინჯი ნაბიჯი" ("steady step"; din.ge echoes Georgian დინჯი) — step-by-step lessons by a Georgian computer-science teacher, live at **https://step.din.ge** (repo `avtotrainer/step`). The content moved here on 2026-12-23 from `avtotrainer/portfolio`, which now serves only the author's one-page portfolio at **https://din.ge** (`site.author_url`; the old pf.din.ge redirects there) and redirects the old article URLs here. Jekyll 4 site built and deployed by GitHub Actions to GitHub Pages; DNS on Cloudflare (step.din.ge must stay **DNS-only / grey cloud**, or GitHub's HTTPS certificate renewal breaks; steps, stem and stema.din.ge are proxied and redirected to step.din.ge). All site content is in **Georgian**; the `README.md` is the upstream "Gradfolio" theme readme and is not relevant.

## Build, preview, deploy

There is no local Ruby on the maintainer's Windows machine — the CI build is the build.

- `.github/workflows/jekyll.yml` builds on **every branch** (`JEKYLL_ENV=production`) but deploys **only from `master`**. Pushing to master publishes live.
- Workflow used so far: work on a branch → push → wait for CI → download the artifact and serve it locally → check in a browser → `git merge --no-ff` into master → push → watch the deploy → verify the live site with curl.
  ```bash
  gh run watch <id> -R avtotrainer/step --exit-status
  gh run download <id> -R avtotrainer/step -n github-pages -D build-<id>
  tar -xf build-<id>/artifact.tar -C build-<id>/site
  python -m http.server 4000 --bind 127.0.0.1   # from build-<id>/site
  ```
- With Ruby available: `bundle install && bundle exec jekyll serve`.
- There are no tests or linters. Check phone/tablet layout too: the site was tuned for 360/390 px phones and 700–1100 px tablets.
- **Post dates:** CI runs in UTC and Jekyll skips future-dated posts, so a post dated "today" in Georgia (UTC+4) may not be built. Date new posts one day back.

## Content model

- **Collections** (all use `layout: post` via `_config.yml` defaults): `_posts` (blog, URL `/blog/:year/:title/`, underscores kept), `_articles`, `_linux`, `_python`, `_envi` (guides; URLs `/<collection>/:name/`, underscores become hyphens, e.g. `google_fonts.md` → `/articles/google-fonts/`), `_projects` (schools — currently hidden, see below).
- `index: false` in front matter hides a duplicate doc from guide listings (e.g. `_linux/szh.md`, `_envi/szh.md` mirror `_articles/szh.md`).
- **Article passport** — front matter `level` (`დამწყები` / `საშუალო` / `გამოცდილი`), `needs`, `goal` render the info card (`_includes/passport.html`) and level chips on cards and the paths page.
- **Learning paths** — `_data/paths.yml` is the single source of ordered "paths" (id, title, glyph, level, desc, steps[url,title]). `_includes/path-box.html` finds the current page's URL in it and renders the top progress box and the bottom "next step" card. It also sets a `found` variable that leaks into page scope (Liquid include assigns are global); `post.html` uses it to hide the normal blog prev/next pager. `/paths/` is `_pages/paths.md`. A new article belongs in a path by adding its URL here; the step count shown on the home page (`_layouts/home.html`, "მთლიანი გზა — N ნაბიჯი") is hard-coded and must be updated by hand.
- **Home page** — `_layouts/home.html` + `_data/home.yml` (topic cards "ხუთი მიმართულება" and the 4-step mini path). The hero "stairs" terminal lists the steps of the first path in `_data/paths.yml`.
- **Schools** are hidden, not deleted: `show_schools: false`, `projects` collection `output: false`, `_pages/projects.md` `published: false`. Re-enabling needs all three plus the nav item.

## Rendering pipeline details

- `_plugins/mtavruli.rb` (post_render hook) converts Georgian Mkhedruli → **Mtavruli** (U+10D0–10FA → U+1C90–1CBA) in every `h1`–`h6` and in any element with class `mt`, text only, so Latin text is unchanged. Headings in Markdown may be written in either script; to get Mtavruli on non-heading elements, add `class="mt"`.
- `_layouts/post.html` wraps every `<table` in `<div class="table-wrap">` via a Liquid `replace` on `content` (horizontal scroll on narrow screens). Use **single quotes** in Liquid string arguments — Liquid has no `\"` escaping.
- Tables marked with the kramdown IAL `{: .cards}` on the line after the table turn into stacked cards on phones. `assets/js/main.js` copies `th` text into each cell's `data-label`.
- `assets/js/main.js` also builds the on-page TOC, adds the "კოპირება" copy button to code blocks (and the `has-copy` class that reserves space for it), and runs the blog tag filter.
- A literal `|` inside a Markdown table cell must be written as `<code>&#124;</code>`; `\|` renders the backslash.
- Styles: a single `assets/css/main.scss`. Mobile rules are grouped in `@media (max-width: 560px/640px)`; the tablet hero layout is in `(min-width: 700px) and (max-width: 1100px)`.

## Comments and analytics

- Comments: Giscus (`_includes/comments.html`), stored in GitHub Discussions of this repo, category *Announcements*. Configured under `giscus:` in `_config.yml`; turn it off per page with `comments: false`. Giscus has no Georgian locale, so `data-lang="en"`.
- Analytics: Cloudflare Web Analytics beacon (`_includes/analytics.html`). The token in `cloudflare_analytics:` is public, not a secret. Loaded only when `JEKYLL_ENV=production`.

## Illustrations

Cover images (`assets/images/posts|guides/<name>.webp`, 1200×675) are generated, not drawn by hand. `_illustrations/gen.py` holds one SVG scene per image (`scenes['guides/…']`), renders it with headless Chrome and converts it to WebP with Pillow. The folder starts with `_`, so Jekyll doesn't publish it.
```bash
python -I -X utf8 _illustrations/gen.py guides/nixos posts/ssh-443   # specific scenes (substring match)
python -I -X utf8 _illustrations/gen.py                              # all
```
- On Windows: pass `-X utf8` (the console is cp1252).
- Escape `<`, `>` and `&` in SVG text.
- Leading spaces collapse in SVG `<text>`: indent code with x offsets or `xml:space="preserve"`.
- Use `geo()` for Georgian display text and `txt()` for monospace.

## Writing conventions (Georgian content)

- Audience: beginners and bright school students. New guides follow a fixed shape:
  - passport front matter;
  - explanation with everyday analogies;
  - `ᲡᲪᲐᲓᲔ ᲗᲐᲕᲐᲓ` exercise with the answer inside `<details>`, plus a „ჭკვიანებისთვის" extra task;
  - `ᲮᲨᲘᲠᲘ ᲨᲔᲪᲓᲝᲛᲔᲑᲘ` (common mistakes);
  - `ᲨᲔᲛᲓᲔᲒᲘ ᲜᲐᲑᲘᲯᲘ` linking to the next step.
- Terminology the author wants: **საქაღალდე** (not დირექტორია/კატალოგი/პაპკა), **დომენი**, **იჰოსტება** (not ჰოსტინგობს).
- Example person in tutorials: „ლუკა მესხი" / `luka`.
- Author's Linux history, used in `_linux/intro.md`: Red Hat → Ubuntu → Manjaro → NixOS. Call NixOS the author's **ბოლო არჩევანი** (latest choice), not "favourite".
- YAML front matter: quote any value that contains `: `.
- `gitu` (add/commit/push in one command) and `npost` (new post skeleton) are the author's helper scripts and are explained in blog posts. They are excluded from the build.
