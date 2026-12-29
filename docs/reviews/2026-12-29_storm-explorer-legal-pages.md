# Review record: Storm Explorer privacy policy and disclaimer

Date reviewed: 29 Dec. 2026.

Pages: `storm-explorer-privacy.html`, `storm-explorer-disclaimer.html`, the site footers, `scripts/prepare_release.py`, `scripts/build_expeditions.py`, `assets/learn.css`, and `tests/test_storm_explorer_legal.py`.

## What changed

Two public legal pages for the Storm Explorer Android app are now in the repository:

- Privacy Policy at `storm-explorer-privacy.html`, the path that must resolve at `https://explorerslegacystudios.com/storm-explorer-privacy.html` for Google Play Console.
- Weather Information Disclaimer at `storm-explorer-disclaimer.html`.

The approved markdown was converted to static HTML. Headings, lists, links, dates, and the contact emails `privacy@explorerslegacystudios.com` and `storm@explorerslegacystudios.com` were kept. The pages use the About header, navigation, colors, and footer. Each numbered section has an in-page anchor, including `#section-8`. The two pages link to each other. Every public page footer now carries small “Storm Explorer Privacy” and “Disclaimer” links.

The pages are readable without JavaScript. They add no tracker and no third-party script. `scripts/prepare_release.py` now stages both files so a later approved release can publish them.

## What did not change

The locked wordmark, the © 2026 copyright line, and the sign-off “Onward to Discovery.” stay as they were. No child-data field, tracker, or catalog code was added. `.els-release-readiness.json` was not edited. This note does not mark the site ready to publish. The live URLs will resolve only after Roger merges this change and later runs the release workflow.

## Tests

`python3 -m unittest discover -s tests -v` was run on 29 Dec. 2026. The run reported OK. It ended with: Ran 18 tests. The new checks are `test_privacy_and_disclaimer_pages_exist_with_headings_and_contacts` and `test_public_pages_link_to_the_storm_explorer_legal_pages`. `python3 scripts/prepare_release.py` printed: Website references and assets validated. Publication readiness: False. This note is the review record. It is not Founder approval.

## Release

Roger Callahan reviews this pull request. Publication still waits for a later readiness commit that names the reviewed commit and changes no other file, and for Roger Callahan to run `els-manual-pages-release.yml`.
