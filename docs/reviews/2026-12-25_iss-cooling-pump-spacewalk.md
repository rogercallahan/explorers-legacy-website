# Review record: ISS cooling-pump spacewalk Learn entry

Date reviewed: 25 Dec. 2026. The NASA Space Station Blog post and the Canadian Space Agency news article were read on 25 Dec. 2026. The article’s added date is 25 Dec. 2026. The NASA post is dated 24 Dec. 2026. The CSA article is dated 23 Dec. 2026. This note is in the same change as the article, so a later release candidate can differ from the reviewed commit only in `.els-release-readiness.json`.

Pages: `learn.html`, `sources.html`, `assets/learn/sources.json`.

## Topic choice

This is a fresh Engineering story from 24 Dec. 2026. NASA reported that astronauts Anil Menon and Joshua Kutryk stepped outside the International Space Station on Christmas Eve to begin thermal repairs after a cooling-loop shutdown. No existing Learn entry mentions this spacewalk, Anil Menon, Joshua Kutryk, the failed pump module, or the 21 Dec. 2026 cooling-loop shutdown. The Cygnus XL article (1 Dec. 2026) covers a cargo arrival at the station and does not cover this repair.

## What was already here

The newest entry in the article library was the OSIRIS-APEX ocean glint article (18 Dec. 2026), at the top of Science. Engineering held the Cygnus XL article (1 Dec. 2026), the Power to Explore article (30 Nov. 2026), the Europa Clipper article (27 Nov. 2026), the Voyager 1 light-day article (19 Nov. 2026), and the earlier Voyager article. No Learn entry mentioned the Christmas Eve cooling-system spacewalk. The new article is an addition at the top of Engineering and at the top of the article library. Those older articles stay as they were. No home-page Learn marker was retargeted. The Home Learn marker still points at `learn.html#sky-viewpoint`.

## What the new article states

A new Engineering article, added 25 Dec. 2026, says two astronauts stepped outside the International Space Station on Christmas Eve to begin repairing part of the station’s cooling system.

- NASA Space Station Blog, Mark A. Garcia, “Astronauts Complete First Spacewalk for Thermal Repairs,” 24 Dec. 2026, is the post-spacewalk report. The lesson uses it for the Christmas Eve date, Anil Menon and Joshua Kutryk, the 6-hour 20-minute spacewalk, the 1:42 p.m. EST conclusion, Menon’s sixth spacewalk, Kutryk’s third, the 287th spacewalk supporting assembly, maintenance, and upgrades, ammonia cooling, two of four quick-disconnect fluid lines removed from the failed pump module, the stuck spool positioning device clamp, photographs for ground engineers, three of five electrical connectors, bolts loosened on the failed and spare pump modules, the adjustable grapple bar, one or more additional spacewalks, and the re-evaluation of planning dates. The lesson’s 12:42 p.m. CT is the Central-time equivalent of 1:42 p.m. EST. The NASA photo caption names the Quest airlock. Checked 25 Dec. 2026. The NASA title uses the word “Complete.” The lesson headline and prose do not use that word.

- Canadian Space Agency, “Joshua Kutryk will head outside the International Space Station for a third time,” 23 Dec. 2026, is the pre-spacewalk report. The lesson uses it for the 21 Dec. 2026 shutdown of one of the station’s two external cooling loops, the precautions that included shutting down nonessential equipment, the statement that the crew stayed safe and the station remained stable, the December 26 follow-up target, and the possible December 29 spacewalk noted before Christmas Eve. Checked 25 Dec. 2026. The CSA page is a preview written before the spacewalk. After the stuck clamp, the lesson’s uncertain paragraph follows NASA’s 24 Dec. statement that dates are being re-evaluated.

- The article keeps a verified list separate from what is still uncertain. The remaining two quick-disconnect fluid lines still have to come off before the spare pump module can go in. The later spacewalk dates are not settled.

- No photograph is on the page. The NASA post shows a photograph of Menon at a handrail. The CSA page shows a NASA/CSA credit image. Those files were left off. No new image was added, and no image credit needs approval. `docs/ip-register.md` was not changed.

- The away-from-the-screen activity asks a trusted adult to compare two cups of warm, not hot, tap water, and to sketch what happens in a paper journal. It does not ask anyone to post the journal. It does not require a public post.

## Sources verified

Both source URLs opened on 25 Dec. 2026. The NASA post is by Mark A. Garcia, dated December 24, 2026, 1:52 p.m. The CSA article is dated 2026-12-23. The CSA URL keeps the published double hyphen in `wil--head`. Each `sources.html#nasa-iss-thermal-spacewalk` and `sources.html#csa-kutryk-third-spacewalk` link resolves. The NASA registry anchor is `iss-walk-hello`. The CSA registry anchor is `iss-walk-cooling`.

## Brand and standard checks

The reader is addressed as Explorer. Calls to action speak to a trusted adult. The lesson headline and prose do not use “complete,” “finished,” “over,” or “ends with.” There is no exclamation mark and no “-zilla” joke. Explorers Legacy names are not used with an apostrophe. The article separates verified reporting from what is still uncertain. No child name or other personal data is collected. No tracker was added. `assets/learn.css` was left unchanged because the existing article, note, and source-link styles cover this page. The article is a starting explanation. It has not been field-tested with children, and it is not a validated assessment.

## Learner notes

The article explains a space-station cooling loop, a stuck clamp, and a change of plan in everyday language. It is a starting explanation. It has not been field-tested with children, and it is not a validated assessment.

## Tests

`python3 -m unittest discover -s tests -v` was run on 25 Dec. 2026. The run reported OK. It ended with: Ran 16 tests in 1.238s. The 16 tests, each ok, were test_all_expedition_routes_and_assets_validate, test_catalog_contract_and_completeness, test_generated_pages_are_current, test_missing_expedition_anchor_fails_release, test_missing_expedition_script_fails_release, test_release_includes_all_catalog_pages_and_portable_data, test_changed_content_rejected, test_hold_never_authorizes, test_locked_wordmark_colors, test_malformed_commit_rejected, test_missing_concurrence_rejected, test_only_record_change_is_ready, test_reference_integrity, test_staged_payload_excludes_workflow, test_every_public_page_links_out_from_the_footer, and test_home_about_and_learn_have_a_shop_callout.

## Release

This note is the review record for the change. It is not Founder approval. `.els-release-readiness.json` was not changed and was not marked ready for this commit. This pull request is not a merge.
