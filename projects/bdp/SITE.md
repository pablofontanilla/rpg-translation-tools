# BDP — Static Site Notes

Deployed Jekyll site for the Spanish translation. This file is the operational reference; PROGRESS.md tracks translation work.

## Where things live

| What | Path | Notes |
|------|------|-------|
| Deployed repo working copy | `projects/bdp/site/` | Local clone of the deployed repo. Has its own `.git` (separate from this monorepo). Not present after a fresh clone of this repo — get it with `git clone https://github.com/bloqueo-esquiva-parada/bloqueo-esquiva-parada.github.io.git projects/bdp/site`. |
| Translation output | `projects/bdp/output/` | Pipeline writes here. Copied into `site/` once at scaffold time. **Now diverges if `site/` is edited directly.** See "Source of truth" below. |
| Original (English) source | `projects/bdp/source/` → `Block-Dodge-Parry-SRD-2/` | Symlinked. Reference only. |

## Deployed site

- URL: <https://bloqueo-esquiva-parada.github.io/>
- Repo: <https://github.com/bloqueo-esquiva-parada/bloqueo-esquiva-parada.github.io>
- Owned by org `bloqueo-esquiva-parada` (created so that `<owner>.github.io` repo serves at root with no baseurl).
- Pages source: **GitHub Actions** (Settings → Pages). Not "Deploy from a branch" — the legacy builder won't handle Jekyll 4.4 + just-the-docs.

## Make a content change

> **Heads up:** `projects/bdp/site/` is a *nested* git repo with its own remote (`bloqueo-esquiva-parada/bloqueo-esquiva-parada.github.io`). The outer monorepo (`pablofontanilla/rpg-translation-tools`) lists `projects/bdp/site/` as untracked and ignores its contents. Committing or pushing from the monorepo root will **not** update the deployed site — you must `cd` into `site/` first.

1. Edit the relevant `.md` in `projects/bdp/site/` (or `_config.yml`, `_sass/custom/custom.scss`, etc.).
2. From `projects/bdp/site/`:
   ```sh
   git add <files>           # prefer named paths over `git add .`
   git commit -m "…"
   git push origin main      # pushes to bloqueo-esquiva-parada.github.io
   ```
3. Workflow `.github/workflows/pages.yml` (in the deployed repo) rebuilds and redeploys on every push to `main` — ~40 s end-to-end.
4. Verify:
   - `gh run list --repo bloqueo-esquiva-parada/bloqueo-esquiva-parada.github.io --limit 3`
   - `gh run watch <id> --repo bloqueo-esquiva-parada/bloqueo-esquiva-parada.github.io`
   - Hard-refresh <https://bloqueo-esquiva-parada.github.io/> once the run is green.

## Build / preview locally

Requires Ruby 3.3 (macOS system Ruby 2.6 won't work). The `PATH` line below is for a Homebrew install on macOS — adjust for your platform.

```sh
export PATH="/opt/homebrew/opt/ruby@3.3/bin:$PATH"
cd projects/bdp/site
bundle install              # one-time; installs into vendor/bundle (gitignored)
bundle exec jekyll serve    # http://localhost:4000
```

The sass deprecation warnings (`darken()` etc.) come from just-the-docs 0.10.1 itself — harmless, identical to the source repo.

## Source of truth for content

Right now `output/` and `site/` are independent copies of the 21 `.md` files. Decision deferred:

- **Option A (default if nothing changes):** edits go straight to `site/`; `output/` becomes a frozen artifact of the translation pipeline. Pro: simple. Con: re-running the pipeline on a chapter overwrites `output/` but doesn't reach `site/` until manually copied.
- **Option B:** keep `output/` as canonical, re-copy to `site/` whenever you publish. Pro: pipeline runs are clean. Con: easy to forget the copy step.

Pick one when the next translation revision comes up.

## What's in `_config.yml` vs the source's

Diff against `Block-Dodge-Parry-SRD-2/_config.yml`:
- `title`, `description`, `footer_content` translated.
- `aux_links`: only the *Related Blogs* label was translated (to *Blogs relacionados*); URLs and the Itch.io / DriveThruRPG labels are unchanged.
- `url: https://bloqueo-esquiva-parada.github.io` (was `https://blockdodgeparry.com`).
- `ga_tracking` + `ga_tracking_anonymize_ip` removed (source's GA property would have leaked).
- Permalinks left in English (`/combat`, `/running-adventures/dungeons`, …) — explicit decision to avoid editing every output `.md`.

Everything else (theme, search config, color_scheme, sass paths, fonts, banner, favicon, workflows) is verbatim from the source.

## Known follow-ups (not blockers)

- Translated `README.md` for the deployed repo (currently no README).
- LICENSE was copied verbatim from source; if you want to add translator attribution, edit it there.
- `.github/dependabot.yml` was deliberately not copied — add it if you want auto-bumps on the GH Actions versions.
- The redundant root-level `Alegreya-VariableFont_wght.ttf` / `Texturina-VariableFont_opsz,wght.ttf` exist because the source has them; nothing references them. Safe to delete if you want to slim the repo.
