# spunkyspiritshq-site

Landing pages for spunkyspiritshq.com (Spunky Spirits Brand License), served by GitHub Pages.

- `/` redirects to spunkyspirits.com/licensee
- `/listing/` password-protected landing page index (contents encrypted; the plain list is not in this repo)
- `/orlando/` Orlando & Central Florida city page
- `/assets/style.css` shared styles for every city page

Rules for all copy: no pricing, no franchise mention, no earnings claims, no 60-day promise.

## Editing city pages

City pages are generated. Edit `_build/template.html` (shared layout and copy) or `_build/cities.py` (per-city text, figures and sources), then run `python3 _build/cities.py .` from the repo root. `_build/` is not published.
