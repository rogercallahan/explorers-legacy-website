# Review record: Games hub, video quizzes, virtual hunt, and social footer

Date reviewed: 29 Dec. 2026. Quiz and hunt sources were opened on 29 Dec. 2026. This note is the review record for the change. It is not Founder approval.

Pages: `games.html`, `quiz.html`, `hunt.html`, plus navigation, hunt clues, and the social footer on the existing public pages. Data: `assets/games/quizzes.json`, `assets/games/hunt.json`. Sources added to `sources.html` and `assets/learn/sources.json`.

## What changed

The Home Games link now opens a Games hub instead of the `#games` Expeditions blurb. The hub lists three video quizzes, the virtual hunt, and coming-soon cards for Daily STEAM Puzzles, Explorer Badges, and a Mars Mission Simulator.

The quiz player reads `assets/games/quizzes.json`. Each answer shows a short why note. The three quizzes are Can You Lick It?, Pluto: Planet or Not?, and Meteor Shower Basics. Each quiz links to https://www.youtube.com/@ExplorersLegacyStudios. The pages do not embed YouTube.

The Case of Professor Quill’s Lost Journal places six STEAM clues on the home page, Learn, About, Signals in the Sky, Sources, and the hunt page. Finding the cache reveals a printable Explorer certificate and a short geocaching primer with Leave No Trace habits. Hunt marks use localStorage key `els-quill-hunt`. No name is collected.

Roger asked, in the same change, for a site-wide social links row. The footer on every public page now shows gold-outline inline SVG icons and handles on navy, with a gold website bar. No reference image of the approved gold closing card was in the repository or `/cursor/stores/bot`, so the row follows that written brief. A Get it on Google Play slot for Storm Explorer is present only as a commented-out block.

## Sources checked

- RSC Periodic Table pages for gold, mercury, sodium, helium, carbon, and chlorine, accessed 29 Dec. 2026.
- IAU vote result, 24 Aug. 2006, and Resolutions B5 and B6.
- NASA Pluto, Pluto Facts, meteoroid/meteor/meteorite, meteor showers, Quadrantids, and NASA Space Place meteor-shower pages.
- Leave No Trace 7 Principles and Geocaching HQ hiding guidelines.

The Can You Lick It? quiz never asks anyone to lick, taste, or handle a chemical. NASA’s Quadrantids page lists peak night 3–4 January 2027.

## Brand and standard checks

The reader is addressed as Explorer. Calls to action speak to families and caregivers. Copy does not say the learning or the adventure is complete, finished, or over. There is no child name field, no login, no ad, and no tracker. Quiz scores are not described as mastery. The games have not been field-tested with children. The locked wordmark stays white and Explorer Gold. The © 2026 footer line stays. `.els-release-readiness.json` was not changed.

## Skip link

Each public page has one skip link. It stays clipped and off-screen until keyboard focus, then appears at the top of the page. A full-page screenshot can paint a `position: fixed` control in the middle of a long page; the live layout keeps the unfocused skip link above the viewport.

## Tests

`python3 -m unittest discover -s tests -v` is the required check for this change.

## Release

This pull request is not a merge and not a publication.
