# Review record: shop and support links

Date reviewed: 17 Dec. 2026.

Pages: `index.html`, `about.html`, `learn.html`, `sources.html`, `signals-in-the-sky.html`, `expeditions/arts.html`, `expeditions/engineering.html`, `expeditions/mathematics.html`, `expeditions/science.html`, `expeditions/technology.html`, `assets/learn.css`, and `scripts/build_expeditions.py`.

## What changed

Families and caregivers can reach the Explorers Legacy Studios Etsy shop and the Buy Me a Coffee page from the footer on every public page. Home, About, and Learn also carry a Shop & Support callout.

- Etsy Shop: https://explorerslegacy.etsy.com — STEAM printable packs & Explorer Journals
- Buy Me a Coffee: https://buymeacoffee.com/explorerslegacy — Support the next adventure

Each of those links opens in a new tab with `rel="noopener noreferrer"`. Assistive technology also hears that the link opens in a new tab. The callout says Etsy and Buy Me a Coffee host those pages and set their own privacy practices. No Etsy or Buy Me a Coffee script, widget, pixel, or embed was added.

The expedition footer is written by `footer()` in `scripts/build_expeditions.py`, so a rebuild keeps the same links. Printed expeditions still hide the footer.

## What did not change

The locked wordmark, the © 2026 copyright line, and the sign-off "Onward to Discovery." stay as they were. No child-data field, tracker, or catalog code was added. `.els-release-readiness.json` was not edited. This note does not mark the site ready to publish.

## Release

Roger Callahan reviews this pull request. Publication still waits for a later readiness commit that names the reviewed commit and changes no other file, and for Roger Callahan to run `els-manual-pages-release.yml`.
