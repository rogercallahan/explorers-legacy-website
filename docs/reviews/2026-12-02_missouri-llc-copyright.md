# Review record: Missouri LLC copyright line

Date reviewed: 2 Dec. 2026.

Pages: `index.html`, `about.html`, `learn.html`, `sources.html`, `signals-in-the-sky.html`, `expeditions/arts.html`, `expeditions/engineering.html`, `expeditions/mathematics.html`, `expeditions/science.html`, `expeditions/technology.html`, and `scripts/build_expeditions.py`.

## What changed

Explorers Legacy Studios became a Missouri LLC on 2 Dec. 2026. The legal name used for this copyright line is Explorers Legacy Studios LLC. Roger Callahan approved this wording and its merge in the request for this change.

Home and About already carried a copyright line. Each now renders “© 2026 Explorers Legacy Studios LLC. All rights reserved.” The period remains so “All rights reserved.” stays its own sentence. Learn, Sources, Signals in the Sky, and the five expedition pages had footers and no copyright line. Each of those footers now includes “© 2026 Explorers Legacy Studios LLC”, with no “All rights reserved.” sentence, in the footer that was already there. The expedition line is written by `footer()` in `scripts/build_expeditions.py`, so a rebuild keeps it.

## What did not change

No privacy, terms, or other legal page was added. Headings, the locked wordmark, and the logo were not edited. Ordinary sentences still say Explorers Legacy Studios. `.els-release-readiness.json` was not edited. This note does not mark the site ready to publish.

## Release

Publication still waits for a later readiness commit that names this reviewed commit and changes no other file, and for Roger Callahan to run `els-manual-pages-release.yml`. The github-pages environment remains the deploy gate.
