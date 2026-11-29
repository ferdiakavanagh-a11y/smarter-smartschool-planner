# Smartschool visual comparison and settings choices

14 November 2026. **Only the slightly redder Smartschool palette has been implemented. All other observations below are proposals for you to choose.** No Settings layout, wording, grouping, behavior or features were changed in this turn.

## Choose by ID

There are **162 numbered observations and choices**, including deliberate differences and unpaired states. They are not 162 confirmed bugs. IDs stay separate by area:

| IDs | Area | Items |
| --- | --- | --- |
| G01–G10 | Shared header, navigation, spacing and controls | 10 |
| T01–T04 | App-specific Tasks page | 4 |
| A01–A06 | Account/setup window | 6 |
| M01–M14 | Messages, inbox and reader | 14 |
| C01–C15 | Composer | 15 |
| P01–P24 | Planner | 24 |
| D01–D20 | Task details | 20 |
| R01–R30 | Results, period menu and reports | 30 |
| L01–L29 | LVS notes and absences | 29 |
| S01–S10 | Apple Design suggestions for Settings | 10 |

For example, choosing **S01, S02 and S05** would mean Dutch label fixes, a readable compact settings layout and clearer unavailable-AI guidance. Choosing a whole area does not automatically authorize every item marked deliberate or a new feature. Overlapping choices are cross-referenced so they can be resolved together before implementation.

## Color change already applied

All Smartschool product copper/orange accents now lean toward brick red: top bar, primary/secondary accent, light/dark selected surfaces, account circle/initial, selected navigation tint, window-control hover and account-setup accent. Liquid Glass retains its prior palette. Grade/status colors and multicolor sender identities retain their separate meanings.

| Role | Before | Now |
| --- | --- | --- |
| Smartschool bar | #A94F22 | #A94732 |
| Main light accent | #B75D28 | #B7503D |
| Main dark accent | #F3AB7F | #F2A48D |
| Secondary light accent | #A85A00 | #A34632 |
| Secondary dark accent | #E2B66D | #E3A58B |
| Pale selected surface | #FFF1E6 | #FFF0EB |
| Dark selected surface | #493021 | #49302B |

The new bar has 5.78:1 contrast with white; the main light accent has 4.97:1. The dark accent against the dark elevated surface has 7.10:1. These measured pairs meet 4.5:1; this is not a full accessibility certification. Values and hue shifts are recorded in [palette verification](palette-verification.json).

## How the comparison was made

All **35 original saved website images** are accounted for in [the reference coverage ledger](reference-coverage.md). Main matching pages were opened directly; the supplemental pages were inspected in labelled overview sheets. The ledger identifies pages with no implemented counterpart rather than pretending they match.

Fresh native app captures use synthetic records, not copied school content. The main comparison set is **1920 × 1080 logical and physical pixels at DPR 1**, rendered full screen. The reader and period menu have additional **1280 × 720 / DPR 1** captures matching their specific reference images. Composer evidence captures the actual separate window, not a compressed embedded preview. The normal Windows 125% rendering and compact 135% text captures are retained as practical context. These are actual renders, not images resized to simulate matching fonts.

Scale checking changed conclusions: the writing body is not too short, and some labels/rings/rows are smaller rather than larger at matching scale. Dates, task counts, names, signatures, lesson content and current-time position are data differences. Browser/OS chrome and JPEG softness are excluded. A screenshot cannot establish unseen website interactions, responsive behavior, animations or server correctness.

Sixteen current screenshots were captured at normal Windows scaling and sixteen at matched 1×, plus two matched smaller references, eight native account/setup captures and eighteen settings/interaction captures: **60 current native images**. The Tasks image was additionally regenerated with upcoming fixture deadlines to expose its list. The manifests record actual sizes and zero QML warnings. Setup fields remained masked and Save was not invoked. No real sync, send, schedule, account change or credentials save was performed.

Settings was independently inspected in both appearances, both color schemes, normal and compact/enlarged-text contexts. Its detailed captures predate the separate palette adjustment and are used for layout/interaction suggestions; the fresh main Settings capture shows the new tint. Real switch press/release/reversal and keyboard traversal were checked. Persistence and every possible error/AI-enabled state were not tested.

## Reading the findings

- **Visible difference:** a concrete distinction in matching saved states. It is a choice, not automatically a bug.
- **Deliberate:** your selected bar navigation, initial avatar, original accent, removed duplicates, app-only features or existing behavior. These remain unless you choose otherwise.
- **Feature/state gap:** no matching app page or website state was observed. Adding functionality or obtaining another reference is a separate decision.
- **Settings suggestion:** a proposed usability improvement using the supplied Apple Design principles. Smartschool remains flat and opaque; Apple material guidance is applied to Liquid Glass where appropriate.

The largest decisions to inspect first are page/pane spacing and density; message unread/action organization; planner toolbar and date convention; task detail panel proportions; results typography and period-menu placement; LVS charts/table hierarchy; then Settings S01/S02/S05. This reading order is not an instruction to implement them.

The executable has not been rebuilt. This report and the palette change are in the workspace; the full comparison does not claim every unseen state or every pixel has been verified.
