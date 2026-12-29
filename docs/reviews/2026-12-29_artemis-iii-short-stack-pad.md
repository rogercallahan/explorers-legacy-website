# Review record: Artemis III SLS short stack Learn entry

Date reviewed: 29 Dec. 2026. The NASA arrival blog post, the NASA rollout blog post, and the NASA coverage news release were read on 29 Dec. 2026. The NASA Artemis III mission page was also opened on 29 Dec. 2026; it describes the later crewed mission and does not report this pad arrival, so the lesson does not use it as a source. The article’s added date is 29 Dec. 2026. The two NASA blog posts are dated 28 Dec. 2026. The coverage release is dated 22 Dec. 2026. This note is in the same change as the article, so a later release candidate can differ from the reviewed commit only in `.els-release-readiness.json`.

Pages: `learn.html`, `sources.html`, `assets/learn/sources.json`.

## Topic choice

This is a fresh Engineering story from 28 Dec. 2026. NASA reported that the Artemis III SLS short stack arrived at Launch Pad 39B for a tanking test. No existing Learn entry mentions Artemis III, the SLS short stack, Launch Pad 39B, crawler-transporter 2, or this tanking test. Earlier Learn articles cover different events, including the Christmas Eve ISS cooling-system spacewalk (25 Dec. 2026) and the Cygnus XL cargo arrival (1 Dec. 2026). Those articles stay as they were.

## What was already here

The newest entry in the article library was the ISS cooling-pump spacewalk article (25 Dec. 2026), at the top of Engineering. Engineering also held the Cygnus XL article (1 Dec. 2026), the Power to Explore article (30 Nov. 2026), the Europa Clipper article (27 Nov. 2026), the Voyager 1 light-day article (19 Nov. 2026), and the earlier Voyager article. No Learn entry mentioned the Artemis III short stack arrival. The new article is an addition at the top of Engineering and at the top of the article library. Those older articles stay as they were. No home-page Learn marker was retargeted. The Home Learn marker still points at `learn.html#sky-viewpoint`.

## What the new article states

A new Engineering article, added 29 Dec. 2026, says NASA’s Artemis III SLS short stack arrived at Launch Pad 39B on Monday, December 28, 2026, ahead of a tanking test.

- NASA Missions Blog, Laura Aguiar, “Artemis III SLS Short Stack Arrives at Pad for Tanking Test,” 28 Dec. 2026, is the arrival report. The lesson uses it for the December 28 date, Launch Pad 39B, Kennedy Space Center in Florida, the short stack of core stage and solid rocket boosters without the upper stage, arrival at about 4 p.m. EST, the journey of about 10 hours from the Vehicle Assembly Building, crawler-transporter 2, the 4-mile trip beginning shortly after 6 a.m., the mobile launcher, the top speed of 0.82 miles per hour, the 212-foot-tall stage, the tanking test of redesigned quick-disconnect interfaces on the liquid hydrogen umbilical line, leaks during Artemis I and Artemis II tanking, and the plan to practice countdown procedures for loading propellant in the coming days. Checked 29 Dec. 2026. The lesson’s 3 p.m. CT is the Central-time equivalent of 4 p.m. EST. The lesson’s 5 a.m. CT is the Central-time equivalent of 6 a.m. EST. NASA wrote “.82 mph” and “an 10-hour journey”; the lesson says 0.82 miles per hour and a journey of about 10 hours. The NASA photo caption names Launch Complex 39B. The lesson uses Launch Pad 39B, the name in the post body.

- NASA Missions Blog, Laura Aguiar, “Artemis III SLS Short Stack Rolls to Pad for Tanking Test,” 28 Dec. 2026, is the morning rollout report. The lesson uses it for the statement that the short stack does not include the Orion spacecraft and for the 3.4-million-pound rocket stacked on the mobile launcher. Checked 29 Dec. 2026. The post also says the trek was expected to take up to 12 hours. The lesson uses the later arrival post’s report of a journey of about 10 hours.

- NASA, Jennifer M. Dooren, “NASA Sets Artemis III Short Stack Rollout, Tanking Test Coverage,” 22 Dec. 2026, is the coverage plan published before the rollout. The lesson uses it for the planned Wednesday, January 6, 2027, 7 a.m. Eastern tanking-test coverage, the Thursday, January 7, 2027, 1 p.m. Eastern news conference, and the statement that those times can change if more time is needed for technical preparations or weather. Checked 29 Dec. 2026. The December 28 arrival post does not restate those January dates. The lesson does not treat the planned times as results.

- The NASA Artemis III mission page, opened 29 Dec. 2026, says Artemis III will carry four crew members and lists launch as 2027. It does not report the December 28 pad arrival or the tanking test. The lesson does not cite that page and does not give a launch date.

- The article keeps a verified list separate from what is still uncertain. The tanking test results are not yet known. Whether the redesigned connections will hold without the earlier leaks is not yet known. The January 6 and January 7 coverage times can change, and the arrival post does not restate them. Launch timing is not given in the rollout and arrival posts used here.

- No photograph is on the page. The NASA arrival post shows a photograph credited to NASA/Jonathan Shaban. The rollout post shows a photograph credited to NASA/Clayton Rougelot. The coverage release shows a photograph credited to NASA/Frank Michaux. Those files were left off. No new image was added, and no image credit needs approval. `docs/ip-register.md` was not changed.

- The away-from-the-screen activity asks a trusted adult to time two short walks and asks the Explorer to write both times in a paper journal. It does not ask anyone to post the journal. It does not require a public post.

## Sources verified

All three source URLs opened on 29 Dec. 2026. The arrival post is by Laura Aguiar, dated December 28, 2026, 5:54 p.m. The rollout post is by Laura Aguiar, dated December 28, 2026, 7:38 a.m. The coverage release is by Jennifer M. Dooren, dated Dec 22, 2026. Each `sources.html#nasa-artemis-iii-short-stack-arrives`, `sources.html#nasa-artemis-iii-short-stack-rolls`, and `sources.html#nasa-artemis-iii-short-stack-coverage` link resolves. The arrival registry anchor is `artemis-stack-hello`. The rollout registry anchor is `artemis-stack-roll`. The coverage registry anchor is `artemis-stack-plan`.

## Brand and standard checks

The reader is addressed as Explorer. Calls to action speak to a trusted adult. The lesson headline and prose do not use “complete,” “finished,” “over,” or “ends with.” There is no exclamation mark and no “-zilla” joke. Explorers Legacy names are not used with an apostrophe. The article separates verified reporting from what is still uncertain. No child name or other personal data is collected. No tracker was added. `assets/learn.css` was left unchanged because the existing article, note, and source-link styles cover this page. The article is a starting explanation. It has not been field-tested with children, and it is not a validated assessment.

## Learner notes

The article explains a slow rocket rollout, a short stack, and a fueling test in everyday language. It is a starting explanation. It has not been field-tested with children, and it is not a validated assessment.

## Tests

`python3 -m unittest discover -s tests -v` was run on 29 Dec. 2026. The run reported OK. It ended with: Ran 16 tests in 1.224s. The 16 tests, each ok, were test_all_expedition_routes_and_assets_validate, test_catalog_contract_and_completeness, test_generated_pages_are_current, test_missing_expedition_anchor_fails_release, test_missing_expedition_script_fails_release, test_release_includes_all_catalog_pages_and_portable_data, test_changed_content_rejected, test_hold_never_authorizes, test_locked_wordmark_colors, test_malformed_commit_rejected, test_missing_concurrence_rejected, test_only_record_change_is_ready, test_reference_integrity, test_staged_payload_excludes_workflow, test_every_public_page_links_out_from_the_footer, and test_home_about_and_learn_have_a_shop_callout.

## Release

This note is the review record for the change. It is not Founder approval. `.els-release-readiness.json` was not changed and was not marked ready for this commit. This pull request is not a merge.
